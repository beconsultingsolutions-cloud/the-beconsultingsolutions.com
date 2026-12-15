// POST /api/intake (→ /.netlify/functions/intake) — Start-here intake with a business-type dropdown.
// Every segment's questions come from /intake/segments.json, so the page and this function can't drift apart.
// Security: same origin allowlist, JSON-only, size cap, honeypot, per-IP rate limit and field allowlists as /api/contact.
import { json, clean, EMAIL_RE, guard, rateLimit, sendEmail, emailHtml, NEXT, env } from '../lib/shared.js';
import CONFIG from '../../intake/segments.json';

const MAX_BODY = 24_000;
const LIMITS = { name: 100, email: 160, phone: 30, business: 120, website: 200, town: 80, src: 40 };

export default async (request, context) => {
  const bad = guard(request); if (bad) return bad;
  const raw = await request.text();
  if (raw.length > MAX_BODY) return json(413, { ok: false, error: 'too_large' });
  let body; try { body = JSON.parse(raw); } catch { return json(400, { ok: false, error: 'bad_json' }); }
  if (!body || typeof body !== 'object' || Array.isArray(body)) return json(400, { ok: false, error: 'bad_json' });
  if (body.company_url) return json(200, { ok: true }); // honeypot

  const ip = context.ip || request.headers.get('x-nf-client-connection-ip') || 'unknown';
  if (!(await rateLimit('intake', ip, 5, { failOpen: true }))) return json(429, { ok: false, error: 'rate_limited' });

  const segKey = clean(body.segment, 30);
  const seg = Object.hasOwn(CONFIG.segments, segKey) ? CONFIG.segments[segKey] : null;
  if (!seg) return json(422, { ok: false, error: 'segment' });

  const d = {};
  for (const [k, max] of Object.entries(LIMITS)) d[k] = clean(body[k], max);
  if (!d.name) return json(422, { ok: false, error: 'name' });
  if (!EMAIL_RE.test(d.email)) return json(422, { ok: false, error: 'email' });
  if (body.consent !== true) return json(422, { ok: false, error: 'consent' });
  if (d.phone && !/^[0-9+().\-\s]{7,30}$/.test(d.phone)) d.phone = '';
  // A website URL or a social handle (@studio); anything else is dropped. Stored as text only, never fetched.
  if (d.website && !/^(https?:\/\/)?[\w.-]+\.[a-z]{2,}([/?#][^\s]*)?$/i.test(d.website) && !/^@[\w.]{1,60}$/.test(d.website)) d.website = '';
  if (/(https?:\/\/|www\.)/i.test(d.name + d.business)) return json(200, { ok: true }); // link spam
  d.src = d.src.replace(/[^\w-]/g, '');

  // Only answers the segment actually asks; choices must be one of the listed options.
  const pick = (q, v) => q.type === 'choice' || q.opts ? (q.opts.includes(v) ? v : '') : clean(v, q.max || 300);
  const a = body.answers && typeof body.answers === 'object' ? body.answers : {};
  const segRows = seg.questions.map(q => [q.q, pick(q, a[q.id])]);
  const core = {};
  for (const [k, q] of Object.entries(CONFIG.core)) core[k] = q.opts ? (q.opts.includes(a[k]) ? a[k] : '') : clean(a[k], q.max || 300);
  if (!core.headache) return json(422, { ok: false, error: 'headache' });

  if (!env('RESEND_API_KEY') || !env('TO_EMAIL') || !env('FROM_EMAIL')) return json(500, { ok: false, error: 'not_configured' });

  const offer = core.stage === 'Not launched yet' && !seg.noBusiness && segKey !== 'nonprofit' ? 'P.E.S. Business Launch' : seg.offer;
  const n = NEXT[offer] || NEXT['Free discovery call'];
  const when = new Date().toLocaleString('en-US', { timeZone: 'America/Chicago', dateStyle: 'medium', timeStyle: 'short' });
  const rows = [
    ['Business type', seg.label], ['Suggested start', offer], ['Name', d.name], ['Email', d.email], ['Phone', d.phone],
    ['Business', d.business], ['Website / social', d.website], ['Town', d.town],
    ['Stage', core.stage], ['Team size', core.team], ...segRows,
    ['Biggest headache', core.headache], ['"Fixed" in 90 days', core.fixed], ['Heard about BECS', core.heard],
    ['Source tag', d.src], ['Received', `${when} CT`]
  ];

  const ownerOk = await sendEmail({
    to: env('TO_EMAIL'), replyTo: d.email,
    subject: `[Intake] [${seg.label}] ${d.name}${d.business ? ' · ' + d.business : ''}`,
    html: emailHtml({ kicker: `New intake · ${seg.label}`, title: `${d.name}${d.business ? ' — ' + d.business : ''}`, intro: 'Reply to this email to respond directly. Log them in the Field Circuit pipeline as source "intake".', rows, steps: n.owner, stepsTitle: 'Your next steps' }),
    text: [`New intake — ${seg.label}`, '', ...rows.filter(r => r[1]).map(([k, v]) => `${k}: ${v}`), '', 'Your next steps:', ...n.owner.map((s, i) => `${i + 1}. ${s}`)].join('\n')
  });
  if (!ownerOk) return json(502, { ok: false, error: 'send_failed' });

  const first = d.name.split(' ')[0];
  await sendEmail({
    to: d.email, replyTo: env('TO_EMAIL'),
    subject: 'We got your intake · The B.E. Consulting Solutions',
    html: emailHtml({ kicker: 'The B.E. Consulting Solutions', title: `Thanks, ${first}.`,
      intro: `Brandon will read your answers personally. Based on what you shared, the likely starting point is ${offer}. Want to talk sooner? Book a free 45-minute call at thebeconsultingsolution.com/book.`,
      steps: n.client, rows: [['Business type', seg.label], ['Suggested start', offer]] }),
    text: [`Thanks, ${first}.`, '', `Brandon will read your answers personally. Likely starting point: ${offer}.`, 'Book a free 45-minute call: https://thebeconsultingsolution.com/book', '', 'What happens next:', ...n.client.map((s, i) => `${i + 1}. ${s}`), '', 'The B.E. Consulting Solutions · 224.306.7126'].join('\n')
  }).catch(() => {});

  // Push the lead into BECS OS (D1 becs-os-core: intakes + client + review task) through the becs-intake Worker.
  // Off until BECS_OS_INTAKE_URL is set AND the Worker's ALLOWED_ORIGINS includes BECS_OS_ORIGIN.
  if (env('BECS_OS_INTAKE_URL')) {
    const os = await fetch(env('BECS_OS_INTAKE_URL'), {
      method: 'POST', headers: {
        'Content-Type': 'application/json', Origin: env('BECS_OS_ORIGIN') || 'https://thebeconsultingsolution.com',
        // With the shared secret, the Worker rate-limits per visitor instead of per Netlify server IP.
        ...(env('BECS_OS_FORWARD_SECRET') ? { 'X-Forward-Secret': env('BECS_OS_FORWARD_SECRET'), 'X-Visitor-IP': ip } : {})
      },
      body: JSON.stringify({ form: `intake-${segKey}`, business_name: d.business || d.name, contact_name: d.name, email: d.email, phone: d.phone,
        source_url: `https://thebeconsultingsolution.com/intake${d.src ? '?src=' + d.src : ''}`,
        answers: { segment: seg.label, offer, website: d.website, town: d.town, ...core, ...Object.fromEntries(seg.questions.map(q => [q.id, pick(q, a[q.id])])) } }),
      signal: AbortSignal.timeout(8000)
    }).catch(err => ({ ok: false, status: String(err).slice(0, 80) }));
    if (!os.ok) console.error('becs-os intake forward failed', os.status);
  }

  if (env('CRM_WEBHOOK_URL')) {
    await fetch(env('CRM_WEBHOOK_URL'), { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...d, segment: segKey, segment_label: seg.label, offer, core, answers: Object.fromEntries(seg.questions.map(q => [q.id, pick(q, a[q.id])])), kind: 'Intake', source: 'intake', submitted_at: new Date().toISOString() }),
      signal: AbortSignal.timeout(8000) }).catch(() => {});
  }
  return json(200, { ok: true, offer });
};
