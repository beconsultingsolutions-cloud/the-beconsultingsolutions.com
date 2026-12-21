"""Adds hover/tap details (deliverables, best-fit stage, readiness) to the à la carte cards in deploy/index.html."""
import json, pathlib, sys

p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')

def once(old, new):
    global s
    assert s.count(old) == 1, ('not unique', old[:80])
    s = s.replace(old, new)

# Draft copy for Brandon's review: what each add-on includes, the stage it fits best, and what should be true first.
D = {
 'One-Liner': (['Short discovery questionnaire', 'Three drafted options, one refined to final', 'Short and long versions for your bio, site and pitches'], 'Pre-launch to year 2', 'You can name who you serve and the problem you solve.'),
 'Messaging Playbook': (['Core message and positioning statement', 'Key messages with proof points', 'Objection responses and talking points', 'A shareable PDF for your team'], 'Year 1 to 3+', 'You have real client conversations to draw from.'),
 'Brand Persona Kit': (['Two to three ideal-client profiles', 'Goals, objections and buying triggers for each', 'Where each one looks for help like yours'], 'Pre-launch to year 2', 'You have a few past or target clients in mind.'),
 'Visual Brand Kit': (['Logo suite: primary, secondary and icon', 'Color palette with print and web codes', 'Type system', 'Files ready for print and web'], 'Pre-launch to year 1, or a rebrand', 'Your business name and one-liner are settled.'),
 'Visual Kit Design': (['Branded templates for posts, slides and documents', 'Editable in Canva', 'A short how-to for using them'], 'Year 1 to 3', 'You already have a logo, colors and fonts.'),
 'Social Cover Sets': (['Profile and cover graphics for each platform you use', "Sized to each platform's specs", 'Editable source files'], 'Any stage', 'Your logo and brand colors are in place.'),
 'Style Guide PDF': (['Logo, color and type rules', "Do's and don'ts with examples", 'One PDF to share with designers and staff'], 'Year 1 to 3+, as more people touch your brand', 'Your visual brand is final.'),
 'Signature Offer Buildout': (['Offer name and promise', "What's included, scope and delivery steps", 'Pricing and package options', 'A one-page offer summary'], 'Pre-launch to year 2', "You've delivered the work informally, or have a clear concept."),
 'Funnel Mapping': (['A visual map from first click to paid client', 'Gaps and drop-off points marked', 'A prioritized fix list'], 'Year 1 to 3', 'Some traffic or leads are already coming in.'),
 'Sales Page Copy': (['Long-form copy from problem to purchase', 'Headline options and calls to action', 'FAQ and objection section'], 'Year 1+', 'Your offer and price are set.'),
 'Product Page Copy': (['Descriptions written around buyer questions', 'Benefit-led bullets and specs', 'Search-friendly product titles'], 'Launch to year 3', 'Products, prices and photos are ready.'),
 'Email Series': (['A welcome or launch series, written', 'Subject lines for each email', 'Loaded and scheduled in your email platform'], 'Launch to year 2', 'You have an email platform and a sign-up form or list.'),
 'Curriculum Buildout': (['Program structured into modules and lessons', 'A learning outcome for each module', 'A delivery outline'], 'Year 1+, once you have taught it live', "You've taught or coached the topic at least once."),
 'System Setup': (['Core tools configured: CRM, email, payments, files', 'Tools connected so work flows between them', 'A short walkthrough of how it runs'], 'Year 1 to 3', 'You know your tools, or want help choosing them.'),
 'Booking System Setup': (['An online scheduling page', 'Reminders and intake questions', 'Payment or deposit at booking', 'Synced to your calendar'], 'Any stage with appointments', 'Your services and session lengths are set.'),
 'Intake Workflow': (['Intake forms built for your clients', 'Automations that qualify and route new leads', 'Confirmation emails'], 'Year 1+, once inquiries come in regularly', 'Sorting inquiries already takes you time.'),
 'Delegation Templates': (['SOPs for your repeat tasks', 'Handoff checklists', 'A simple task tracker'], '1 to 3+ years, ready to hand off work', "You're doing the same tasks every week."),
 'VA Onboarding Kit': (['Access and tools list', 'SOPs for their first tasks', 'A first-week plan with check-ins'], '1 to 3+ years, bringing on help', "You're hiring, or just hired, an assistant."),
 'Speaker One-Sheet': (['One-page profile: bio, topics and audiences', 'Headshot and contact details', 'Print and digital versions'], 'Year 2+', 'You have one to three topics you can speak on.'),
 'Press Kit': (['Short and long bio', 'Story angles and fast facts', 'Headshot and logo pack', 'A press-ready PDF'], 'Year 2+, with news to share', 'You have a launch, milestone or story worth covering.'),
 'Media Pitch Guide': (['Story angles matched to outlets', 'Pitch email templates', 'A follow-up plan'], 'Year 2+', 'Your messaging is clear.'),
 'Ad Briefs': (['A monthly brief: angle, copy, visuals and audience', 'Variations to test', 'Adjustments based on last month'], 'Year 1+, running or ready to run ads', 'You have an ad budget and an offer that already sells.'),
 'Email Sequences': (['A new sequence each month', 'Written around your current offers', 'Loaded in your email platform'], 'Year 1+, with a growing list', 'You have an active list and offers to promote.'),
 'Social Media Templates': (['Fresh templates each month', 'Posts, stories and carousels', 'Editable in Canva'], 'Year 1+, posting regularly', 'Your brand kit is in place.'),
 'Strategy & Operations Session': (['A short questionnaire before we meet', 'A focused working session on one problem', 'A written action plan afterwards'], 'Any stage', 'You can name the one problem you want solved.'),
 'B.E. Accelerator Program': (['Kickoff and a 90-day plan', 'Regular working sessions', 'Builds and templates for your priority', 'An end-of-program review'], '1 to 3+ years, with one clear growth priority', 'You can set aside time each week to act on the plan.'),
 'Brand Identity & Positioning': (['Audience and competitor research', 'Positioning and messaging', 'Full visual identity', 'Brand guide'], 'Pre-launch, or a rebrand at any stage', "You're ready to commit to a direction."),
 'Go-To-Market Launch Strategy': (['Market and audience plan', 'Channel and pricing plan', 'Launch timeline and asset list', 'Launch metrics to track'], 'Pre-launch, or launching a new offer', 'Your offer is built, or close to it.'),
}
details = {k: {'inc': v[0], 'stage': v[1], 'ready': v[2]} for k, v in D.items()}

# 1. Data, next to ADDONS
once("GROUP_NOTES = {", "ADDON_DETAILS = " + json.dumps(details, ensure_ascii=False, indent=1).replace('\n', '\n    ') + ";\n  GROUP_NOTES = {")

# 2. State: which card is open (tap/click/keyboard) and which was just closed while hovered
once("addonFilter: 'all', picked: [],", "addonFilter: 'all', openAddon: null, openBy: null, noHover: null, hoverIn: null, picked: [],")

# 3. Card data
once("""        return { name: a.name, d: a.d,""", """        const det = this.ADDON_DETAILS[a.name] || { inc: [], stage: '', ready: '' };
        const open = this.state.openAddon === a.name;
        return { name: a.name, d: a.d,
          inc: det.inc.map(t => ({ t })), stage: det.stage, ready: det.ready,
          openClass: (open ? 'is-open' : '') + (this.state.noHover === a.name ? ' no-hover' : ''),
          expanded: open ? 'true' : 'false', detailsLabel: open ? 'Close' : 'Details', footTab: open ? '-1' : '0', footHidden: open ? 'true' : 'false',
          detailsAria: (open ? 'Close details for ' : 'Show details for ') + a.name,
          panelId: 'addon-' + a.name.toLowerCase().replace(/[^a-z0-9]+/g, '-'),
          // Close suppresses hover only if the pointer is on this card right now (until it leaves).
          toggleDetails: () => this.setState(s => s.openAddon === a.name ? { openAddon: null, openBy: null, noHover: s.hoverIn === a.name ? a.name : null } : { openAddon: a.name, openBy: 'click', noHover: null }),
          // Mouse hover drives the same open state as the button, so aria-expanded always matches what is shown.
          // Hover never replaces a panel someone opened on purpose (click, tap or keyboard), or one that has keyboard focus inside it.
          enterCard: () => { const st = this.state; const ch = { hoverIn: a.name };
            if (window.matchMedia && window.matchMedia('(hover: hover)').matches && st.noHover !== a.name && st.openAddon !== a.name && (st.openAddon === null || st.openBy === 'hover')
                && !(document.activeElement && document.activeElement.closest && document.activeElement.closest('.addon-more'))) { ch.openAddon = a.name; ch.openBy = 'hover'; }
            this.setState(ch); },
          // Leaving closes a hover-opened panel, unless focus is inside the panel itself (then blurCard closes it when focus leaves).
          leaveCard: (e) => { const st = this.state; const ch = { hoverIn: null }; if (st.noHover === a.name) ch.noHover = null;
            const panel = e && e.currentTarget && e.currentTarget.querySelector && e.currentTarget.querySelector('.addon-more'); const focusInside = panel && panel.contains(document.activeElement);
            if (st.openAddon === a.name && st.openBy === 'hover' && !focusInside) { ch.openAddon = null; ch.openBy = null; }
            this.setState(ch); },
          blurCard: (e) => { const st = this.state; const panel = e && e.currentTarget && e.currentTarget.querySelector && e.currentTarget.querySelector('.addon-more'); const next = e && e.relatedTarget;
            if (panel && next && panel.contains(next)) return;
            if (st.openAddon === a.name && st.openBy === 'hover' && st.hoverIn !== a.name) this.setState({ openAddon: null, openBy: null }); },""")

# 4. Styles. The panel shows only for is-open; hover (mouse devices) and the Details button both set that state,
#    so aria-expanded always matches what is shown. Close beats hover until the pointer leaves the card.
once("""    @media (prefers-reduced-motion: reduce)""", """    .addon-card { position: relative; }
    .addon-card.is-open { z-index: 5; }
    .addon-more { position: absolute; top: -1px; left: -1px; right: -1px; min-height: calc(100% + 2px); box-sizing: border-box; z-index: 1; display: flex; flex-direction: column; padding: 3.25rem 1.25rem 1.25rem; background: var(--card); border: 1px solid var(--brand-purple); border-radius: inherit; box-shadow: var(--shadow-lift); opacity: 0; visibility: hidden; transition: opacity .2s, visibility .2s; }
    .addon-top { position: relative; z-index: 2; }
    .addon-card.is-open .addon-more { opacity: 1; visibility: visible; }
    .addon-btn:focus-visible { outline: 2px solid var(--brand-purple) !important; outline-offset: 2px !important; }
    @media (prefers-reduced-motion: reduce)""")

# 5. Template
once("""                    <span class="becs-pill {{ a.badgeClass }}" style="align-self: flex-start;">{{ a.badge }}</span>""",
"""                    <div class="addon-top" style="display: flex; align-items: center; justify-content: space-between; gap: 0.5rem;">
                      <span class="becs-pill {{ a.badgeClass }}">{{ a.badge }}</span>
                      <button type="button" class="addon-btn" onClick="{{ a.toggleDetails }}" aria-controls="{{ a.panelId }}" aria-expanded="{{ a.expanded }}" aria-label="{{ a.detailsAria }}" style="all: unset; cursor: pointer; font-size: 0.75rem; font-weight: 500; color: var(--brand-purple); border-bottom: 1px solid currentColor;">{{ a.detailsLabel }}</button>
                    </div>""")
once("""                    <p style="margin: 0; font-size: 0.875rem; color: var(--muted-foreground); flex: 1; text-wrap: pretty;">{{ a.d }}</p>
                    <div style="margin-top: 0.5rem; display: flex;""",
"""                    <p style="margin: 0; font-size: 0.875rem; color: var(--muted-foreground); flex: 1; text-wrap: pretty;">{{ a.d }}</p>
                    <div class="addon-more" id="{{ a.panelId }}" role="region" aria-label="{{ a.name }} details">
                      <p class="eyebrow" style="margin: 0; font-size: 0.6875rem; color: var(--brand-purple);">What you get</p>
                      <ul style="margin: 0.375rem 0 0; padding-left: 1.1rem; font-size: 0.8125rem; line-height: 1.45;">
                        <sc-for list="{{ a.inc }}" as="x" hint-placeholder-count="3"><li>{{ x.t }}</li></sc-for>
                      </ul>
                      <p class="eyebrow" style="margin: 0.75rem 0 0; font-size: 0.6875rem; color: var(--brand-purple);">Best fit</p>
                      <p style="margin: 0.25rem 0 0; font-size: 0.8125rem;">{{ a.stage }}</p>
                      <p class="eyebrow" style="margin: 0.75rem 0 0; font-size: 0.6875rem; color: var(--brand-purple);">Ready when</p>
                      <p style="margin: 0.25rem 0 0; font-size: 0.8125rem;">{{ a.ready }}</p>
                      <div style="margin-top: auto; padding-top: 1rem; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0.5rem;">
                        <p style="margin: 0; font-family: var(--font-display); font-size: 1.5rem; line-height: 1; color: var(--brand-purple);">{{ a.priceTxt }} <span style="font-family: var(--font-body); font-size: 0.8125rem; color: var(--muted-foreground);">{{ a.unit }}</span></p>
                        <button type="button" class="addon-btn" onClick="{{ a.toggle }}" style="all: unset; cursor: pointer; font-size: 0.8125rem; font-weight: 500; padding: 0.4rem 0.75rem; border-radius: var(--radius-md); border: 1px solid var(--brand-purple); background: {{ a.btnBg }}; color: {{ a.btnColor }};">{{ a.btnLabel }}</button>
                      </div>
                    </div>
                    <div class="addon-foot" aria-hidden="{{ a.footHidden }}" style="margin-top: 0.5rem; display: flex;""")
# the card's own Add button: out of Tab order while the panel covers it
once("""<button type="button" onClick="{{ a.toggle }}" style="all: unset; cursor: pointer; font-size: 0.8125rem; font-weight: 500; padding: 0.4rem 0.75rem; border-radius: var(--radius-md); border: 1px solid var(--brand-purple); background: {{ a.btnBg }}; color: {{ a.btnColor }}; transition""",
     """<button type="button" class="addon-btn" tabindex="{{ a.footTab }}" onClick="{{ a.toggle }}" style="all: unset; cursor: pointer; font-size: 0.8125rem; font-weight: 500; padding: 0.4rem 0.75rem; border-radius: var(--radius-md); border: 1px solid var(--brand-purple); background: {{ a.btnBg }}; color: {{ a.btnColor }}; transition""")
once("""<article class="becs-card" style="padding: 1.25rem; display: flex; flex-direction: column; gap: 0.5rem; border: 1px solid {{ a.cardBorder }};""",
     """<article class="becs-card addon-card {{ a.openClass }}" onMouseEnter="{{ a.enterCard }}" onMouseLeave="{{ a.leaveCard }}" onBlur="{{ a.blurCard }}" style="padding: 1.25rem; display: flex; flex-direction: column; gap: 0.5rem; border: 1px solid {{ a.cardBorder }};""")

# Changing the filter closes any open panel (its card may no longer be shown, which would otherwise block hover).
once("""go: () => this.setState({ addonFilter: k }),""", """go: () => this.setState({ addonFilter: k, openAddon: null, openBy: null, noHover: null }),""")

# 6. Honest-claims note
once("""Prices are starting points. Monthly items are billed alongside a SUCCEED partnership.</p>""",
     """Prices are starting points. Monthly items are billed alongside a SUCCEED partnership. "Best fit" is a guide to when each add-on tends to help most, not a promise of results.</p>""")

blk = s[s.find('ADDONS = ['):s.find('];', s.find('ADDONS = ['))]
missing = [a for a in __import__('re').findall(r"name:'([^']+)', price", blk) if a not in D]
assert not missing, missing
p.write_text(s, encoding='utf-8'); print('ok', len(D), 'add-ons')
