#!/usr/bin/env python3
"""Travel Rules Wire — blueprint rebuild 27 Dec 2026.
Figma prototype design (TravelWire.tsx) applied to real data/URLs.
Run: python3 build.py  (build_new.py is copied over build.py at lock)
"""
import json, os, html as H, re
from build_data import POSTS, APPLIES, BASE, INDEXNOW_KEY

ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "27 Dec 2026"
ETIAS_LINE = "Not live · Planned Apr–Jun 2027 · €20 · Nothing to pay today"
CATEGORIES = {"authorisations": "Authorizations", "arrival-forms": "Arrival Forms", "scam-alerts": "Scam Alerts"}

# slug -> (verdict line, status pill, tone, checked date)
VERDICTS = {
 "ees-entry-exit-system-traveller-checklist": ("EES · Free · Live since 10 Apr 2026", "Free", "green", "5 Dec 2026"),
 "tdac-scam-warning-the-official-card-is-free": ("TDAC · Free · Official card only", "Free", "green", CHECKED),
 "india-e-arrival-card-who-files-when-and-where": ("India e-Arrival Card · Free · 72-hour window", "Free", "green", "5 Dec 2026"),
 "mdac-and-sg-arrival-card-malaysia-singapore": ("MDAC + SG Arrival Card · Both free", "Free", "green", "5 Dec 2026"),
 "nzeta-ivl-total-cost-maths": ("NZ$117 app / NZ$123 web · IVL included", "Live", "green", CHECKED),
 "canada-eta-ca7-only-official-price": ("Canada eTA · CA$7 · Only official price", "Live", "green", CHECKED),
 "eta-il-25-shekels-mandatory-january-2025": ("ETA-IL · ₪25 · Mandatory since 1 Jan 2025", "Live", "green", "5 Dec 2026"),
 "etias-no-start-date-december-2026": (ETIAS_LINE, "Not live", "amber", CHECKED),
 "etias-fee-20-euros-not-7": ("ETIAS fee · €20 in law · Not €7 · Nothing to pay today", "Not live", "amber", CHECKED),
 "uk-eta-20-pounds-enforcement-february-2026": ("UK ETA · £20 · Enforced since 25 Feb 2026", "Live", "green", CHECKED),
 "esta-fee-40-62-september-2025": ("ESTA · $40.62 · $10.62 if refused", "Live", "green", CHECKED),
 "k-eta-exemption-extended-31-december-2027": ("K-ETA · ₩10,000 · Exempt countries to 31 Dec 2027", "Live", "green", CHECKED),
 "fake-etias-sites-spot-in-30-seconds": (ETIAS_LINE, "Not live", "amber", CHECKED),
}
TITLES = {
 "ees-entry-exit-system-traveller-checklist": "EES Traveler Checklist: European Border Changes",
 "tdac-scam-warning-the-official-card-is-free": "TDAC Scam Warning: Thailand's Card Is Free",
 "india-e-arrival-card-who-files-when-and-where": "India e-Arrival Card: Who Files, When, Where",
 "mdac-and-sg-arrival-card-malaysia-singapore": "MDAC + SG Arrival Card: Malaysia & Singapore",
 "nzeta-ivl-total-cost-maths": "NZeTA Cost: NZ$117 App or NZ$123 Web (IVL Included)",
 "canada-eta-ca7-only-official-price": "Canada eTA: CA$7 Is the Only Official Price",
 "eta-il-25-shekels-mandatory-january-2025": "ETA-IL: Israel's 25-Shekel Authorization",
 "etias-no-start-date-december-2026": "ETIAS Start Date: Planned Apr–Jun 2027, Not Live Yet",
 "etias-fee-20-euros-not-7": "ETIAS Fee Is €20, Not €7: The 2025 Law",
 "uk-eta-20-pounds-enforcement-february-2026": "UK ETA £20: Enforcement Since February 2026",
 "esta-fee-40-62-september-2025": "ESTA Costs $40.62: Current Official Fee",
 "k-eta-exemption-extended-31-december-2027": "K-ETA Exemption Extended to 31 December 2027",
 "fake-etias-sites-spot-in-30-seconds": "Fake ETIAS Sites: Spot One in 30 Seconds",
}
US = [("authorisations","authorizations"),("authorisation","authorization"),("Authorisations","Authorizations"),
 ("Authorisation","Authorization"),("travellers","travelers"),("traveller","traveler"),("Travellers","Travelers"),
 ("Traveller","Traveler"),("travelling","traveling"),("generalises","generalizes"),("rumours","rumors"),
 ("enrolment","enrollment"),("maths","math"),("organisation","organization"),("favourite","favorite")]
def us(t):
    t = t.replace("NZ Traveller Declaration","NZ\u0001Declaration").replace("travellerdeclaration","traveller\u0001declaration")
    for a,b in US: t = t.replace(a,b)
    return t.replace("NZ\u0001Declaration","NZ Traveller Declaration").replace("traveller\u0001declaration","travellerdeclaration")
def esc(s): return H.escape(us(str(s)), quote=True)

ICONS = {
 "arrow":'<path d="M4 12h15m-6-6 6 6-6 6"/>', "external":'<path d="M8 16 19 5m-8 0h8v8"/><path d="M18 14v5H5V6h5"/>',
 "shield":'<path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11Z"/><path d="m8.5 11.8 2.4 2.4 4.7-4.7"/>',
 "warning":'<path d="M10.3 4.8 2.8 18a1.5 1.5 0 0 0 1.3 2.2h15.8a1.5 1.5 0 0 0 1.3-2.2L13.7 4.8a2 2 0 0 0-3.4 0Z"/><path d="M12 9v4m0 3h.01"/>',
 "link":'<path d="m10 13 4-4m-6 7-1 1a3.5 3.5 0 0 1-5-5l4-4a3.5 3.5 0 0 1 5 0m2 0 1-1a3.5 3.5 0 0 1 5 5l-4 4a3.5 3.5 0 0 1-5 0" transform="translate(1 0)"/>',
 "chevron":'<path d="m6 9 6 6 6-6"/>', "menu":'<path d="M4 6h16M4 12h16M4 18h16"/>', "close":'<path d="m6 6 12 12M18 6 6 18"/>',
 "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "globe":'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
 "check":'<path d="m5 12 4 4L19 6"/>', "plus":'<path d="M12 5v14M5 12h14"/>', "minus":'<path d="M5 12h14"/>',
 "calc":'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h1m3 0h1m3 0h.1M8 15h1m3 0h1m3 0h.1"/>',
 "file":'<path d="M6 3h8l4 4v14H6zM14 3v5h4M9 12h6m-6 4h6"/>',
 "lock":'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3m-4 4v3"/>',
 "x":'<path d="m7 7 10 10M17 7 7 17"/>',
 "info":'<circle cx="12" cy="12" r="9"/><path d="M12 11v5m0-8h.01"/>',
 "search":'<circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/>',
 "scale":'<path d="M12 4v16M6 20h12M12 6H5m7 0h7M5 6l-2.5 6a3.5 3.5 0 0 0 5 0L5 6Zm14 0-2.5 6a3.5 3.5 0 0 0 5 0L19 6Z"/>',
 "board":'<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M4 10h16M10 10v10"/>',
 "news":'<rect x="4" y="5" width="14" height="15" rx="2"/><path d="M18 9h1.5A1.5 1.5 0 0 1 21 10.5V18a2 2 0 0 1-2 2M8 9h6m-6 4h6m-6 4h4"/>',
 "bookmark":'<path d="M7 4h10v16l-5-3.5L7 20Z"/>',
 "route":'<circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="5" r="2.5"/><path d="M8.5 19H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h.5" stroke-dasharray="3 3"/>',
 "wallet":'<rect x="3" y="6" width="18" height="13" rx="3"/><path d="M3 10h18M16.5 15h.01"/>',
 "flag":'<path d="M5 21V4m0 1h11l-2.5 3.5L16 12H5"/>',
}
def icon(name, size=20):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')
PILL_ICON = {"green":"check", "amber":"clock", "coral":"x", "blue":"info"}
def pill(text, tone="blue"):
    ic = "file" if text in CATEGORIES.values() else PILL_ICON.get(tone, "info")
    return f'<span class="pill pill-{tone}">{icon(ic,12)}{esc(text)}</span>'
def checked_html(date=CHECKED, label="Checked"):
    return f'<span class="checked">{icon("clock",14)}{label}: {date}</span>'
def ad(slot):
    return f'<div class="ad-slot" data-slot="{slot}" aria-label="Advertisement"></div>'

NAV = [
 ("Checker","shield",[("Official-Site Checker","/checker/","Check a web address"),("Paid a Middleman","/paid-a-middleman/","Compare what you paid")]),
 ("Fees","calc",[("Fee Calculator","/fee-calculator/","Total for your group"),("Status Board","/status-board/","16 systems at a glance"),("Compare","/etias-vs-esta-vs-uk-eta-vs-canada-eta/","Compare six authorizations")]),
 ("Systems","globe",[("ETIAS","/posts/etias-no-start-date-december-2026/","European Union"),("NZeTA","/posts/nzeta-ivl-total-cost-maths/","New Zealand"),("UK ETA","/posts/uk-eta-20-pounds-enforcement-february-2026/","United Kingdom"),("ESTA","/posts/esta-fee-40-62-september-2025/","United States"),("K-ETA","/posts/k-eta-exemption-extended-31-december-2027/","South Korea"),("TDAC","/posts/tdac-scam-warning-the-official-card-is-free/","Thailand")]),
 ("Scam Desk","warning",[("Fake Sites","/category/scam-alerts/","Spot the warning signs"),("Scam Alerts","/posts/fake-etias-sites-spot-in-30-seconds/","Read dated alerts")]),
 ("More","file",[("All Posts","/posts/","Browse the wire"),("About","/about/","How we check"),("Privacy","/privacy/","What stays in your browser")]),
]
ITEM_ICON = {"Official-Site Checker":"shield","Paid a Middleman":"wallet","Fee Calculator":"calc",
 "Status Board":"board","Compare":"scale","ETIAS":"flag","NZeTA":"flag","UK ETA":"flag","ESTA":"flag",
 "K-ETA":"flag","TDAC":"flag","Fake Sites":"warning","Scam Alerts":"warning","All Posts":"news",
 "About":"info","Privacy":"lock"}
def logo():
    return ('<a class="logo" href="/" aria-label="Travel Rules Wire home">'
            '<img src="/logo.svg?v=2" width="40" height="40" alt="">'
            '<span class="logo-word">Travel<span class="blue">Rules</span></span>'
            '<span class="logo-badge"><i aria-hidden="true"></i>WIRE</span></a>')
def header(current=""):
    groups = ""
    for name, ic, items in NAV:
        idx = next((i for i,(_,u,_) in enumerate(items) if u == current), 0)
        links = "".join(
            f'<a class="nav-item{" active" if i==idx else ""}" href="{u}"><span class="ic">{icon(ITEM_ICON.get(n,ic),17)}</span>'
            f'<span><strong>{esc(n)}</strong><span class="sub">{esc(s)}</span></span></a>'
            for i,(n,u,s) in enumerate(items))
        groups += (f'<div class="nav-group"><button type="button" class="nav-btn" aria-expanded="false" '
                   f'aria-haspopup="true">{name}{icon("chevron",13)}</button>'
                   f'<div class="nav-menu"><div class="nav-menu-in">{links}</div></div></div>')
    mobile = ""
    for name, ic, items in NAV:
        links = "".join(f'<a href="{u}">{esc(n)}</a>' for n,u,_ in items)
        mobile += (f'<div class="m-group"><button type="button" class="m-btn" aria-expanded="false">'
                   f'{name}{icon("chevron",16)}</button><div class="m-items">{links}</div></div>')
    return f"""<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="shell header-in">
{logo()}
<nav class="main-nav" aria-label="Main navigation">{groups}</nav>
<a class="btn btn-primary btn-pill header-cta" href="/checker/">{icon("shield",17)}Check a site</a>
<button type="button" class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-nav">{icon("menu")}</button>
</div>
<nav class="shell mobile-nav" id="mobile-nav" aria-label="Mobile navigation">{mobile}
<a class="btn btn-primary" href="/checker/">Check a site</a></nav>
</header>
"""
def footer():
    links = "".join(f'<a class="small-link" href="{u}">{n}</a>' for n,u in
        [("Checker","/checker/"),("Calculator","/fee-calculator/"),("Board","/status-board/"),
         ("Compare","/etias-vs-esta-vs-uk-eta-vs-canada-eta/"),("About","/about/"),("Privacy","/privacy/")])
    return f"""<footer class="site-footer"><div class="shell footer-in">
<div>{logo()}<p class="tag">Real fee. Official link. Before you pay.</p>
<p class="fine">Privacy: not verified yet (checker claim not independently verified). Fees and rules checked 27 Dec 2026. Official source per rule: not verified yet — confirm on the official portal before you travel or pay.</p>
<p class="fine">Independent. Not a government website. We never file applications and never charge for anything. Sister sites: <a href="https://eta-atlas.pages.dev">ETA Atlas</a> · <a href="https://arrival-atlas.pages.dev">Arrival Atlas</a></p></div>
<div class="footer-links">{links}</div>
</div></footer>
<script src="/assets/js/wire.js?v=20270102" defer></script>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/saved.js" defer></script><script>if("serviceWorker" in navigator)addEventListener("load",function(){{navigator.serviceWorker.register("/sw.js").catch(function(){{}})}})</script>
</body></html>
"""
META_DESC = {  # SEO 28 Dec: concise keyword metas only; visible card text unchanged
 "/posts/nzeta-ivl-total-cost-maths/": "NZeTA cost 2026: NZ$17 app or NZ$23 web plus NZ$100 IVL = NZ$117 or NZ$123 total. Official Immigration New Zealand fee, IVL exemptions and who pays.",
 "/posts/etias-no-start-date-december-2026/": "When does ETIAS start? Not live yet. Planned Apr-Jun 2027, fee \u20ac20, nothing to pay today. Official EU status and how to spot fake ETIAS sites.",
 "/posts/canada-eta-ca7-only-official-price/": "Canada eTA cost: CA$7 is the only official price. Any site charging more is a middleman. Official link, validity and who needs an eTA.",
 "/posts/ees-entry-exit-system-traveller-checklist/": "EES entry/exit system checklist: free, live at European borders. What changes for non-EU travelers, fingerprints, photo and 90/180-day rule.",
 "/posts/eta-il-25-shekels-mandatory-january-2025/": "ETA-IL cost: Israel electronic travel authorization is 25 shekels, mandatory since 1 Jan 2025. Official link, who must apply and validity.",
 "/posts/india-e-arrival-card-who-files-when-and-where/": "India e-Arrival Card: free, who must file, 72-hour window and the official link. Do not pay a middleman for a free arrival card.",
 "/posts/k-eta-exemption-extended-31-december-2027/": "K-ETA exemption extended to 31 Dec 2027 for exempt countries. K-ETA fee \u20a910,000 where required, official link and who still must apply.",
 "/posts/mdac-and-sg-arrival-card-malaysia-singapore/": "MDAC Malaysia and SG Arrival Card Singapore: both free. Who files, deadlines and official links for each digital arrival card.",
 "/posts/tdac-scam-warning-the-official-card-is-free/": "Thailand TDAC is free: the official Thailand Digital Arrival Card costs nothing. Spot TDAC scam sites charging a fee, official link inside.",
 "/posts/uk-eta-20-pounds-enforcement-february-2026/": "UK ETA cost \u00a320, enforced since Feb 2026. Official GOV.UK link, who needs a UK ETA, validity and how long approval takes.",
 "/checker/": "Is this ETA site real? Paste a travel authorization URL for an official, not-official or unknown verdict, the real fee and the one official link.",
 "/fee-calculator/": "ETA fee calculator: family total at official prices. NZeTA NZ$117 app / NZ$123 web with IVL, ETIAS \u20ac20 planned, UK ETA \u00a320, ESTA $40.62.",
}
def head(title, desc, path, extra="", noindex=False, lang="en", hreflang=""):
    title, desc = us(title), us(META_DESC.get(path, desc))
    if len(title) > 62 and title.endswith(" | Travel Rules Wire"):
        title = title[: -len(" | Travel Rules Wire")]  # keyword front kept exact; brand in og:site_name
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    crumb = ""
    if path != "/" and not noindex:
        name = title.split(" | ")[0].split(" — ")[0].strip()
        data = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},
            {"@type":"ListItem","position":2,"name":name,"item":BASE+path}]}
        crumb = '<script type="application/ld+json">' + json.dumps(data) + '</script>\n'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-GM7TTQ431P"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-GM7TTQ431P');</script>
{canon}{hreflang}
<meta property="og:site_name" content="Travel Rules Wire">
<meta property="og:type" content="{'article' if path.startswith('/posts/') and path != '/posts/' else 'website'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Travel Rules Wire — Real fee. Official link. Before you pay.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<meta name="theme-color" content="#06264D">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=logo28dec">
{crumb}{extra}</head>
"""
def faq_block(items, title="FAQ"):
    rows = "".join(f'<details><summary>{esc(q)}{icon("chevron",17)}</summary><p>{esc(a)}</p></details>' for q,a in items)
    return f'<section><div class="section-head"><h2>{esc(title)}</h2></div><div class="card faq-card">{rows}</div></section>'
def faq_schema(items):
    data = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":us(q),"acceptedAnswer":{"@type":"Answer","text":us(a)}} for q,a in items]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>\n'
HOME_FAQS = [
 ("Is this a government website?","No. Travel Rules Wire is independent. Applications and payments happen on official sites."),
 ("Does the checker store my link?","No. It checks the hostname in your browser against a curated list."),
 ("Can I apply for ETIAS now?","No. ETIAS is not live. It is planned for Apr–Jun 2027 at €20, and nothing is payable today."),
 ("Why is a site charging more?","It may be a third-party service. Compare the official fee before paying."),
]
def check_form(form_id, dark=False):
    return f"""<form class="check-form{' plain' if not dark else ''}" id="{form_id}" novalidate>
<span class="link-ic">{icon("link",22)}</span>
<input type="text" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false"
 placeholder="Paste the site address" aria-label="Paste the site address">
<button class="btn btn-primary" type="submit">Check {icon("arrow",17)}</button></form>
<p class="form-error" id="{form_id}-error" role="alert" hidden>Enter a valid web address.</p>
<div class="try-row"><span class="try-label">Try:</span>
<button type="button" class="try-chip" data-sample="https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta"><i></i>Official gov.uk</button>
<button type="button" class="try-chip fake" data-sample="https://gov.uk.travel-eta.example/"><i></i>Fake lookalike</button></div>"""

RADAR = """<svg class="hero-radar" viewBox="0 0 670 505" aria-hidden="true">
<defs><pattern id="grid-dot" width="11" height="11" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#78B5F5" opacity=".24"/></pattern>
<pattern id="land-dot" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.15" fill="#79B9F9" opacity=".52"/></pattern>
<radialGradient id="radar-fill"><stop stop-color="#2064AC" stop-opacity=".55"/><stop offset="1" stop-color="#103D71" stop-opacity=".05"/></radialGradient></defs>
<rect width="670" height="505" fill="url(#grid-dot)"/>
<g transform="translate(386 247)" fill="none" stroke="#67ACFA" stroke-opacity=".24">
<circle r="199" fill="url(#radar-fill)"/><circle r="225" stroke-dasharray="2 6"/><circle r="158"/><circle r="113"/>
<ellipse rx="199" ry="89"/><ellipse rx="199" ry="146"/><ellipse rx="93" ry="199"/><ellipse rx="145" ry="199"/>
<path d="M-199 0h398M0-199v398"/></g>
<path fill="url(#land-dot)" d="m212 187 22-32 29-9 5-21 44-22 47 7 34 18-11 20-43 10-16 28 5 29-30 34-20-20-14-37-28 5zm99 65 33-18 33 13 40 27-15 43-20 10-10 36-30 36-17-24 10-44-21-43zm107-90 25-38 60-18 52 25 48 9 19 34-13 27-41 13-16 35-29-27-33 10-9-35-30-4-22-18zm35 36 41 17 17 29-22 57-26 21-23-35-18-34 12-40zm89 118 33-27 34 13 14 29-26 19-35-5z"/>
<path d="M118 326C257 443 410 29 613 121M163 104c153 10 285 293 473 212" stroke="#52A4FF" stroke-width="1.5" stroke-dasharray="5 7" fill="none" opacity=".58"/>
</svg>"""
STRIP = [("ETIAS","Not live","€20","/posts/etias-no-start-date-december-2026/",True),
 ("EES","Live","Free","/posts/ees-entry-exit-system-traveller-checklist/",False),
 ("UK ETA","Live","£20","/posts/uk-eta-20-pounds-enforcement-february-2026/",False),
 ("ESTA","Live","$40.62","/posts/esta-fee-40-62-september-2025/",False),
 ("K-ETA","Exempt to 2027","","/posts/k-eta-exemption-extended-31-december-2027/",True),
 ("TDAC","Live","Free","/posts/tdac-scam-warning-the-official-card-is-free/",False)]
FEES = [("NZ","NZeTA","NZ$117","/posts/nzeta-ivl-total-cost-maths/"),
 ("GB","UK ETA","£20","/posts/uk-eta-20-pounds-enforcement-february-2026/"),
 ("US","ESTA","$40.62","/posts/esta-fee-40-62-september-2025/"),
 ("CA","Canada eTA","CA$7","/posts/canada-eta-ca7-only-official-price/")]
CHANGES = [("ETIAS planned Apr–Jun 2027","European Union · €20 · Nothing to pay today","27 Dec 2026","/posts/etias-no-start-date-december-2026/"),
 ("NZeTA total NZ$117 / NZ$123","New Zealand · IVL included","27 Dec 2026","/posts/nzeta-ivl-total-cost-maths/"),
 ("ESTA fee $40.62","United States · Since 16 Oct 2026","27 Dec 2026","/posts/esta-fee-40-62-september-2025/"),
 ("K-ETA exemption to 31 Dec 2027","South Korea · ₩10,000 if required","27 Dec 2026","/posts/k-eta-exemption-extended-31-december-2027/")]
def page_home():
    strip = "".join(f'<a href="{u}"><span class="s-name"><span class="dot{" amber" if amb else ""}"></span>{n}{icon("arrow",13)}</span>'
                    f'<span class="s-sub">{s}{f"<span aria-hidden=true>·</span><strong>{f}</strong>" if f else ""}</span></a>'
                    for n,s,f,u,amb in STRIP)
    fees = "".join(f'<a class="card fee-card" href="{u}"><span class="top"><span class="fee-code">{c}</span>{icon("arrow",17)}</span>'
                   f'<span class="fee-name">{n}</span><span class="fee-amt">{a}</span>{checked_html()}</a>' for c,n,a,u in FEES)
    changes = "".join(f'<a href="{u}"><span><span class="c-name">{esc(n)}</span><br><span class="c-detail">{esc(d)}</span></span>'
                      f'<span class="c-date">{dt}</span>{icon("arrow",16)}</a>' for n,d,dt,u in CHANGES)
    body = f"""{header("/")}
<main id="main" tabindex="-1">
<section class="hero">{RADAR}<div class="shell hero-grid"><div class="hero-order">
<div class="hero-title-wrap"><div class="hero-pill"><i></i>DATED · SOURCED · OFFICIAL LINKS ONLY</div>
<h1>Real fee. Official link.<br><span class="hl">Before you pay.</span></h1></div>
<div class="hero-check">{check_form("home-check", dark=True)}</div>
</div>
<div class="preview" aria-hidden="true"><div class="preview-card">
<div class="preview-top"><span class="overline">Checker preview</span>{icon("shield",20)}</div>
<div class="preview-domain"><span>{icon("lock",16)} gov.uk</span>{pill("Official","green")}</div>
<div class="preview-fee"><span>UK ETA <span class="amt">£20</span></span><span>Fee snapshot</span></div>
<div style="margin-top:8px">{checked_html()}</div></div>
<div class="preview-fake">{icon("warning",18)}<span>gov.uk.travel-eta.example</span>{pill("Not official","coral")}</div></div>
</div></section>
<div class="strip"><div class="shell strip-grid">{strip}</div></div>
<div class="shell page">
{ad("native")}
<section><div class="section-head"><h2>Popular fees</h2><a class="small-link" href="/status-board/">Status Board {icon("arrow",16)}</a></div>
<div class="fee-grid">{fees}</div></section>
<div class="home-cols"><section><div class="section-head"><h2>Latest changes</h2></div>
<div class="card change-list">{changes}</div></section>
<section class="scam-card"><span class="ic">{icon("warning")}</span><h2>Scam desk</h2>
<p>Fake sites. Real warning signs.</p><a class="btn btn-secondary" href="/category/scam-alerts/">Spot a fake {icon("arrow",16)}</a></section></div>
{ad("page-top")}
{faq_block(HOME_FAQS)}
{ad("in-content")}
</div></main>
{footer()}"""
    extra = faq_schema(HOME_FAQS)
    return head("Travel Rules Wire — Real Fee. Official Link. Before You Pay.",
        "Check if a travel authorization site is official. Real fees, official links, dated: ETIAS planned Apr–Jun 2027 €20, UK ETA £20, ESTA $40.62, NZeTA NZ$117.",
        "/", extra) + body

def page_checker():
    body = f"""{header("/checker/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Checker</p><h1>Official-Site Checker</h1></div>
<div id="verdict" hidden></div>
<section class="card panel">{check_form("checker-form")}
<p class="checked" style="margin-top:12px">{icon("lock",16)}Runs in your browser. Nothing stored.</p></section>
<div id="checker-ad" hidden>{ad("native")}</div>
<section class="card panel"><div class="section-head"><h2>30-second test</h2></div>
<ol class="steps"><li><span class="n">1</span>Read the full hostname.</li>
<li><span class="n">2</span>Compare it with the official domain.</li>
<li><span class="n">3</span>Open the official link in a new tab.</li></ol></section>
</div></main>
{footer()}"""
    return head("Official-Site Checker — Is This ETA Site Real? | Travel Rules Wire",
        "Paste a travel authorization web address and get a verdict: Official, Not official, or Unknown — with the real fee and the one official link. Runs in your browser.",
        "/checker/") + body

CALC = [("etias","ETIAS"),("nzeta","NZeTA"),("uk-eta","UK ETA"),("esta","ESTA"),("canada","Canada eTA"),
        ("k-eta","K-ETA"),("australia","Australia ETA"),("tdac","TDAC Free")]
def page_calculator():
    chips = "".join(f'<button type="button" class="chip" data-id="{i}" aria-pressed="{"true" if i=="nzeta" else "false"}">{n}</button>' for i,n in CALC)
    body = f"""{header("/fee-calculator/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Fees</p><h1>Fee Calculator</h1></div>
<section class="card panel source-bar"><div><span id="calc-pill">{pill("Live","green")}</span>
<div class="big"><span class="sub" id="calc-total-sub">Family total · 1 traveler</span>
<span class="total" id="calc-total">NZ$117</span>
<span class="sub" id="calc-etias-note" hidden>{ETIAS_LINE}</span></div>
<div style="margin-top:8px"><span id="calc-checked">{checked_html()}</span></div></div>
<div><a class="btn btn-primary" id="calc-official" href="https://nzeta.immigration.govt.nz/" target="_blank" rel="noopener noreferrer">Official site {icon("external",15)}</a></div></section>
<div class="two-col calc-cols"><section class="card panel"><div class="section-head"><h2>Trip details</h2></div>
<div class="chips" id="calc-chips">{chips}</div>
<div style="margin-top:20px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;border-top:1px solid var(--line);padding-top:16px">
<span style="font-weight:700">Travelers</span><div class="stepper">
<button type="button" class="btn btn-secondary" id="calc-minus" aria-label="Fewer travelers" disabled>{icon("minus",17)}</button>
<output id="calc-count" aria-live="polite">1</output>
<button type="button" class="btn btn-secondary" id="calc-plus" aria-label="More travelers">{icon("plus",17)}</button></div></div>
<div id="calc-nz-options" style="margin-top:16px;display:flex;flex-wrap:wrap;align-items:center;gap:12px">
<div class="chips"><button type="button" class="chip" data-web="app" aria-pressed="true">App</button>
<button type="button" class="chip" data-web="web" aria-pressed="false">Web</button></div>
<label class="check-row"><input type="checkbox" id="calc-ivl-exempt">IVL exempt</label></div></section>
<section class="card panel"><div class="section-head"><h2>Per person</h2></div>
<dl class="facts" id="calc-per-person"><div><dt>Application</dt><dd>NZ$17</dd></div>
<div><dt>IVL</dt><dd>NZ$100</dd></div><div><dt>Payable today</dt><dd>NZ$117</dd></div></dl></section></div>
{ad("native")}
{ad("page-top")}
</div></main>
{footer()}"""
    return head("Fee Calculator — Family Total for ETA, ESTA, ETIAS | Travel Rules Wire",
        "Real official fee times your travelers: NZeTA NZ$117 app or NZ$123 web with IVL, UK ETA £20, ESTA $40.62, Canada eTA CA$7. Checked 27 Dec 2026.",
        "/fee-calculator/") + body

def page_middleman():
    opts = "".join(f'<option value="{i}"{" selected" if i=="nzeta" else ""}>{n}</option>' for i,n in CALC)
    body = f"""{header("/paid-a-middleman/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Checker</p><h1>Paid a Middleman?</h1></div>
<section class="card panel source-bar"><div><span id="mid-pill">{pill("Live","green")}</span>
<div class="big"><span id="mid-verdict" aria-live="polite">You paid NZ$240. Official total NZ$117.</span>
<span class="sub" id="mid-above">NZ$123 above the official total</span></div>
<div style="margin-top:8px"><span id="mid-checked">{checked_html()}</span></div></div>
<div><a class="btn btn-primary" id="mid-official" href="https://nzeta.immigration.govt.nz/" target="_blank" rel="noopener noreferrer">Official site {icon("external",15)}</a></div></section>
{ad("native")}
<div class="two-col"><section class="card panel"><div class="section-head"><h2>Payment</h2></div>
<label class="flabel">Scheme<select class="field" id="mid-scheme">{opts}</select></label>
<label class="flabel" style="margin-top:16px">Amount paid (<span id="mid-prefix">NZ$</span>)
<input class="field" type="number" min="0" step="0.01" value="240" id="mid-amount"></label>
<p class="empty-note" id="mid-error" role="status" hidden>Enter a nonnegative amount.</p></section>
<section class="card panel"><div class="section-head"><h2>Official status checks</h2></div>
<div id="mid-links" style="display:grid;gap:4px"></div></section></div>
<section class="card panel"><div class="section-head"><h2>Request a refund</h2></div>
<ol class="steps"><li><span class="n">1</span>Save your receipt and the seller's terms.</li>
<li><span class="n">2</span>Ask the seller for a refund in writing.</li>
<li><span class="n">3</span>If unresolved, ask your payment provider about a dispute.</li></ol></section>
{ad("page-top")}
</div></main>
{footer()}"""
    return head("Paid a Middleman? Compare With the Official Fee | Travel Rules Wire",
        "Paid more than the official ETA, ESTA, ETIAS or NZeTA fee? Compare what you paid with the real total and find the official status check and refund steps.",
        "/paid-a-middleman/") + body

# name, region, status, fee, validity, stay, url, domain, checked
BOARD = [
 ("ETIAS","European Union","Not live","€20","Up to 3 years","90 days / 180 days","https://travel-europe.europa.eu/etias_en","travel-europe.europa.eu",CHECKED),
 ("EES","European Union","Free","Free","At the border","90 days / 180 days","https://travel-europe.europa.eu/ees_en","travel-europe.europa.eu","5 Dec 2026"),
 ("UK ETA","United Kingdom","Live","£20","Up to 2 years","Usually 6 months","https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta","gov.uk",CHECKED),
 ("ESTA","United States","Live","$40.62","Up to 2 years","90 days","https://esta.cbp.dhs.gov/","esta.cbp.dhs.gov",CHECKED),
 ("K-ETA","South Korea","Live","₩10,000","Up to 3 years","By nationality","https://www.k-eta.go.kr/","k-eta.go.kr",CHECKED),
 ("TDAC","Thailand","Free","Free","Single arrival","Per entry permission","https://tdac.immigration.go.th/","tdac.immigration.go.th",CHECKED),
 ("NZeTA","New Zealand","Live","NZ$117","Up to 2 years","Usually 3 months","https://nzeta.immigration.govt.nz/","nzeta.immigration.govt.nz",CHECKED),
 ("Canada eTA","Canada","Live","CA$7","Up to 5 years","Usually 6 months","https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/apply.html","canada.ca",CHECKED),
 ("Australia ETA","Australia","Live","A$20","Up to 1 year","3 months per visit","https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/electronic-travel-authority-601","immi.homeaffairs.gov.au",CHECKED),
 ("ETA-IL","Israel","Live","₪25","Up to 2 years","90 days","https://israel-entry.piba.gov.il/","israel-entry.piba.gov.il","5 Dec 2026"),
 ("SG Arrival Card","Singapore","Free","Free","Single arrival","Per entry permission","https://www.ica.gov.sg/enter-transit-depart/entering-singapore/sg-arrival-card","ica.gov.sg","5 Dec 2026"),
 ("MDAC","Malaysia","Free","Free","Single arrival","Per entry permission","https://imigresen-online.imi.gov.my/mdac/main","imigresen-online.imi.gov.my","5 Dec 2026"),
 ("India e-Arrival Card","India","Free","Free","Single arrival","Per entry permission","https://indianvisaonline.gov.in/earrival","indianvisaonline.gov.in","5 Dec 2026"),
 ("NZ Traveller Declaration","New Zealand","Free","Free","Single arrival","Per entry permission","https://www.travellerdeclaration.govt.nz/","travellerdeclaration.govt.nz","5 Dec 2026"),
 ("Visit Japan Web","Japan","Free","Free","Single arrival","Per entry permission","https://www.vjw.digital.go.jp/","vjw.digital.go.jp","5 Dec 2026"),
 ("eTravel","Philippines","Free","Free","Single trip","Per entry permission","https://etravel.gov.ph/","etravel.gov.ph","5 Dec 2026"),
]
POST_BY_SYSTEM = {"ETIAS":"etias-no-start-date-december-2026","EES":"ees-entry-exit-system-traveller-checklist",
 "UK ETA":"uk-eta-20-pounds-enforcement-february-2026","ESTA":"esta-fee-40-62-september-2025",
 "K-ETA":"k-eta-exemption-extended-31-december-2027","TDAC":"tdac-scam-warning-the-official-card-is-free",
 "NZeTA":"nzeta-ivl-total-cost-maths","Canada eTA":"canada-eta-ca7-only-official-price",
 "ETA-IL":"eta-il-25-shekels-mandatory-january-2025","MDAC":"mdac-and-sg-arrival-card-malaysia-singapore",
 "SG Arrival Card":"mdac-and-sg-arrival-card-malaysia-singapore","India e-Arrival Card":"india-e-arrival-card-who-files-when-and-where"}
BOARD_FAQS = [
 ("Can I apply for ETIAS today?","No. ETIAS is not live. It is planned for Apr–Jun 2027 at €20, and nothing is payable today."),
 ("Which authorizations are open now?","UK ETA £20, ESTA $40.62, Canada eTA CA$7, Australia ETA A$20 app charge, NZeTA NZ$117 app or NZ$123 web with IVL, ETA-IL ₪25, and K-ETA ₩10,000 unless exempt to 31 Dec 2027."),
 ("Which arrival forms are free?","TDAC, MDAC, SG Arrival Card, India e-Arrival Card, NZ Traveller Declaration, Visit Japan Web and eTravel are free on their official sites."),
 ("When should I file an arrival form?","Most open 3 days — 72 hours — before arrival. Filing inside the window on the official site is the whole task."),
]
def board_table(rows, compare=False):
    head_cells = ["System","Status","Fee","Validity"] + (["Stay"] if compare else []) + ["Official domain","Checked date"]
    thead = "".join(f'<th scope="col">{h}</th>' for h in head_cells)
    trs = ""
    for name,region,status,fee,validity,stay,url,domain,checked in rows:
        tone = "amber" if status == "Not live" else "green"
        slug = POST_BY_SYSTEM.get(name)
        name_html = f'<a href="/posts/{slug}/">{esc(name)}</a>' if slug else esc(name)
        cells = [f'<th scope="row">{name_html}<br><span class="empty-note">{esc(region)}</span></th>',
                 f'<td>{pill(status,tone)}</td>', f'<td><strong>{esc(fee)}</strong></td>', f'<td>{esc(validity)}</td>']
        if compare: cells.append(f'<td>{esc(stay)}</td>')
        cells += [f'<td><a class="small-link" href="{url}" target="_blank" rel="noopener noreferrer">{esc(domain)} {icon("external",15)}</a></td>',
                  f'<td>{checked}</td>']
        search = esc(f"{name} {region} {domain}".lower())
        trs += f'<tr data-status="{status}" data-search="{search}">' + "".join(cells) + "</tr>"
    return (f'<div class="card table-card"><div class="table-scroll" role="region" aria-label="Data table" tabindex="0">'
            f'<table class="data"><thead><tr>{thead}</tr></thead><tbody>{trs}</tbody></table></div></div>')
def page_board():
    filters = "".join(f'<button type="button" class="chip" data-filter="{f}" aria-pressed="{"true" if f=="All" else "false"}">{f}</button>'
                      for f in ["All","Live","Not live","Free"])
    body = f"""{header("/status-board/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Fees</p><h1>Status Board</h1></div>
<div class="card board-bar"><span>16 systems · Official links</span>{checked_html()}</div>
<div class="board-tools"><input class="field" id="board-search" type="search" placeholder="Search systems" aria-label="Search systems">
<div class="chips" id="board-filters">{filters}</div></div>
{board_table(BOARD)}
<p class="card panel empty-note" id="board-empty" role="status" hidden>No systems match your search.</p>
{ad("native")}
{faq_block(BOARD_FAQS)}
{ad("page-top")}
</div></main>
{footer()}"""
    return head("Travel Authorization Status Board — Fees & Official Sites",
        "16 travel authorizations and arrival forms: status, official fee, validity, official domain and checked date per row. ETIAS not live, planned Apr–Jun 2027.",
        "/status-board/", faq_schema(BOARD_FAQS)) + body
def page_compare():
    names = ["ETIAS","ESTA","UK ETA","Canada eTA","NZeTA","K-ETA"]
    rows = [next(r for r in BOARD if r[0] == n) for n in names]
    body = f"""{header("/etias-vs-esta-vs-uk-eta-vs-canada-eta/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Fees</p><h1>ETIAS vs ESTA vs UK ETA vs Canada eTA</h1></div>
<div class="card board-bar"><span>6 authorizations · Official links</span>{checked_html()}</div>
{board_table(rows, compare=True)}
<section class="card panel"><div class="section-head"><h2>Verdict</h2></div>
<p>{ETIAS_LINE}. ESTA $40.62, UK ETA £20, Canada eTA CA$7, NZeTA NZ$117 app / NZ$123 web, K-ETA ₩10,000 unless exempt to 31 Dec 2027. Apply only on the official domain in the table.</p>
<div class="related-row"><a class="btn btn-primary" href="/checker/">Check a site</a>
<a class="btn btn-secondary" href="/fee-calculator/">Fee Calculator</a></div></section>
{ad("native")}
{faq_block(BOARD_FAQS[:2])}
{ad("page-top")}
</div></main>
{footer()}"""
    return head("ETIAS vs ESTA vs UK ETA vs Canada eTA — Fees & Validity",
        "One table: ETIAS planned Apr–Jun 2027 €20 not live, ESTA $40.62, UK ETA £20, Canada eTA CA$7, NZeTA NZ$117, K-ETA ₩10,000. Official sites, checked 27 Dec 2026.",
        "/etias-vs-esta-vs-uk-eta-vs-canada-eta/", faq_schema(BOARD_FAQS[:2])) + body

def post_title(p): return TITLES.get(p["slug"], us(p["title"]))
def cat_links(p):
    return " · ".join(f'<a href="/category/{c}/">{CATEGORIES[c]}</a>' for c in p["cats"])
def save_button(p):
    cat = CATEGORIES[p["cats"][0]] if p["cats"] else ""
    return (f'<button type="button" class="save-btn" data-save data-slug="{p["slug"]}" '
            f'data-title="{esc(post_title(p))}" data-url="/posts/{p["slug"]}/" '
            f'data-category="{esc(cat)}" aria-pressed="false">Save</button>')
def post_card(p):
    cat = CATEGORIES[p["cats"][0]] if p["cats"] else ""
    return (f'<a class="card panel post-card" href="/posts/{p["slug"]}/" data-category="{esc(cat)}" '
            f'data-search="{esc((post_title(p)+" "+p["desc"]).lower())}">{pill(cat)}'
            f'<h3>{esc(post_title(p))}</h3><p class="p-desc">{esc(p["desc"])}</p>'
            f'<p class="p-date">{p["date_label"]}</p></a>')
def refresh_etias(p):
    p = dict(p); body = []
    for kind, text in p["body"]:
        t = text
        t = t.replace("ETIAS still has no start date: the December 2026 status, sourced",
                      "ETIAS start date: planned Apr–Jun 2027, not live yet")
        t = t.replace("No announcement of a specific date had been made when the Wire desk checked the portal on 4 December 2026.",
                      "The European Commission's 1 December 2026 communication plans entry into operation for the second quarter of 2027 (April–June). That is a planning window, not a fixed date: the exact date will be announced several months ahead, and an optional period of at least six months is expected after launch. The Wire desk re-checked this on 27 December 2026.")
        t = t.replace("Until then, this post's headline stands: no start date.",
                      "Until the official portal fixes the date, the position stands: planned Apr–Jun 2027, not live, nothing to pay today.")
        t = t.replace("We will not publish a start date until the official portal does.",
                      "We will not publish a fixed start date until the official portal does.")
        body.append((kind, t))
    # ensure the Q2 2027 fact is in the opening even if wording drifted
    if not any("Apr" in t and "2027" in t for _, t in body[:3]):
        body.insert(1, ("p", "Update, 27 December 2026: the European Commission plans ETIAS entry into operation for the second quarter of 2027 (April–June), at €20. That is a planning window, not a fixed date. ETIAS is not live, no applications are collected, and nothing is payable today."))
    p["body"] = body
    p["desc"] = "ETIAS is not live. The EU plans entry into operation for Apr–Jun 2027 at €20, with the exact date announced months ahead. Nothing to pay today — any site selling ETIAS now is fake."
    return p
def body_html(p):
    out = []
    for idx, (kind, text) in enumerate(p["body"]):
        if kind == "h2":
            out.append(f"<h2>{esc(text)}</h2>")
        else:
            t = esc(text)
            for a, b in [("ETA Atlas runs a free checker", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> runs a free checker'),
                         ("Arrival Atlas covers the other half", '<a href="https://arrival-atlas.pages.dev">Arrival Atlas</a> covers the other half'),
                         ("ETA Atlas tracks every major", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> tracks every major'),
                         ("ETA Atlas runs the cross-system check", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> runs the cross-system check'),
                         ("ETA Atlas keeps the comparison", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> keeps the comparison')]:
                t = t.replace(a, b)
            out.append(f"<p>{t}</p>")
        if idx == 3:
            out.append(ad("page-top"))
    return "\n".join(out)
def post_faqs(p):
    line, status, tone, checked = VERDICTS[p["slug"]]
    return [("What is the official position?", line + f". Checked {checked}."),
            ("Where do I apply or check?", "Only on the official site linked in the verdict card. Any other site charging more is a third party."),
            ("Is Travel Rules Wire a government website?", "No. It is independent. Applications and payments happen on official sites.")]
def page_post(p):
    if p["slug"] == "etias-no-start-date-december-2026":
        p = refresh_etias(p)
    line, status, tone, checked = VERDICTS[p["slug"]]
    faqs = post_faqs(p)
    others = "".join(post_card(o) for o in POSTS if o["slug"] != p["slug"])[:0]
    related = [o for o in POSTS if o["slug"] != p["slug"]][:3]
    related_html = "".join(post_card(o) for o in related)
    hreflang = ""
    lang_row = ""
    if p["slug"] == "nzeta-ivl-total-cost-maths":
        hreflang = (f'<link rel="alternate" hreflang="en" href="{BASE}/posts/nzeta-ivl-total-cost-maths/">'
                    f'<link rel="alternate" hreflang="de" href="{BASE}/de/nzeta-kosten/">'
                    f'<link rel="alternate" hreflang="x-default" href="{BASE}/posts/nzeta-ivl-total-cost-maths/">\n')
        lang_row = ('<div class="lang-row"><a class="btn btn-secondary active" href="/posts/nzeta-ivl-total-cost-maths/" hreflang="en">EN</a>'
                    '<a class="btn btn-secondary" href="/de/nzeta-kosten/" hreflang="de">DE</a></div>')
    schema = {"@context":"https://schema.org","@type":"Article","image":BASE+"/assets/og.png","inLanguage":"en",
        "headline":post_title(p),"description":us(p["desc"]),"datePublished":p["date"],
        "dateModified":"2026-12-28",
        "mainEntityOfPage":BASE+f'/posts/{p["slug"]}/',
        "author":{"@type":"Organization","name":"Travel Rules Wire"},
        "publisher":{"@type":"Organization","name":"Travel Rules Wire"}}
    extra = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>\n' + faq_schema(faqs)
    applies = f'<p class="post-meta">{esc(APPLIES[p["slug"]])}</p>' if p["slug"] in APPLIES else ""
    body = f"""{header()}
<main id="main" tabindex="-1"><div class="shell page">
<section class="card panel source-bar"><div>{pill(status,tone)}
<div class="big">{esc(line)}</div>
<div style="margin-top:8px">{checked_html(checked)}</div></div>
<div><a class="btn btn-primary" href="{p["official"]}" target="_blank" rel="noopener noreferrer">Official site {icon("external",15)}</a></div></section>
{ad("native")}
<article class="article">
<p class="crumb"><a href="/">Home</a> / {cat_links(p)}</p>
<div class="title-tag"><h1>{esc(post_title(p))}</h1>{lang_row}</div>
<p class="post-meta">By the Wire desk · {p["date_label"]} · Checked {checked}</p>
{applies}
<p>{save_button(p)}</p>
{body_html(p)}
<div class="source-box"><h2>Official source — the only link you need</h2>
<p><a href="{p["official"]}" target="_blank" rel="noopener noreferrer">{esc(p["official_label"])}</a></p>
<p class="empty-note">Source: {esc(p["source"])}. Checked {checked}. Confirm on the official site before you travel — rules change.</p></div>
</article>
{faq_block(faqs)}
<div class="card panel related-row"><a class="btn btn-primary" href="/checker/">Check a site</a>
<a class="btn btn-secondary" href="/fee-calculator/">Fee Calculator</a>
<a class="btn btn-secondary" href="/status-board/">Status Board</a></div>
{ad("in-content")}
<section><div class="section-head"><h2>Related</h2><a class="small-link" href="/posts/">All Posts {icon("arrow",16)}</a></div>
<div class="post-grid">{related_html}</div></section>
</div></main>
{footer()}"""
    return head(post_title(p) + " | Travel Rules Wire", p["desc"], f'/posts/{p["slug"]}/', extra, hreflang=hreflang) + body

def page_posts():
    filters = "".join(f'<button type="button" class="chip" data-filter="{f}" aria-pressed="{"true" if f=="All" else "false"}">{f}</button>'
                      for f in ["All","Authorizations","Arrival Forms","Scam Alerts"])
    cards = "".join(post_card(p) for p in POSTS)
    body = f"""{header("/posts/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">The Wire</p><h1>All Posts</h1></div>
<div class="search-row"><input class="field" id="posts-search" type="search" placeholder="Search posts" aria-label="Search posts">
<div class="chips" id="posts-filters">{filters}</div></div>
<div class="post-grid" id="posts-grid">{cards}</div>
<p class="card panel empty-note" id="posts-empty" role="status" hidden>No posts match your search.</p>
{ad("native")}
</div></main>
{footer()}"""
    return head("All Posts — Travel Rules Wire",
        "Every Travel Rules Wire post: ETIAS, UK ETA, ESTA, NZeTA, K-ETA and arrival forms — dated, sourced, official links only.",
        "/posts/") + body
def page_category(slug):
    name = CATEGORIES[slug]
    posts = [p for p in POSTS if slug in p["cats"]]
    cards = "".join(post_card(p) for p in posts) or '<p class="empty-note">No posts filed here yet.</p>'
    extra = ""
    if slug == "scam-alerts":
        signs = ["The actual hostname does not match.","A free form asks for payment.",
                 "A site promises early access or guaranteed approval.","A link uses @ to disguise the hostname."]
        rows = "".join(f'<label class="check-row"><input type="checkbox" class="sign-check">{esc(s)}</label>' for s in signs)
        extra = f"""<section class="card panel stop-card">{pill("Stop before paying","coral")}
<div style="margin-top:8px"><a class="btn btn-primary" href="/checker/">Check a site</a></div></section>
<section class="card panel"><div class="section-head"><h2>Fake-site signs</h2></div>{rows}
<p class="empty-note" id="sign-count" aria-live="polite">0 warning signs marked</p></section>
<section class="card panel"><div class="section-head"><h2>30-second test</h2></div>
<ol class="steps"><li><span class="n">1</span>Read the full hostname.</li>
<li><span class="n">2</span>Compare it with the official domain.</li>
<li><span class="n">3</span>Open the official link in a new tab.</li></ol></section>"""
    body = f"""{header(f"/category/{slug}/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Category</p><h1>{name}</h1></div>
{extra}
<div class="post-grid">{cards}</div>
{ad("native")}
</div></main>
{footer()}"""
    return head(f"{name} — Travel Rules Wire",
        f"Every Travel Rules Wire post in {name}: dated, sourced, and ending with the official government link only.",
        f"/category/{slug}/") + body

def page_german():
    hreflang = (f'<link rel="alternate" hreflang="en" href="{BASE}/posts/nzeta-ivl-total-cost-maths/">'
                f'<link rel="alternate" hreflang="de" href="{BASE}/de/nzeta-kosten/">'
                f'<link rel="alternate" hreflang="x-default" href="{BASE}/posts/nzeta-ivl-total-cost-maths/">\n')
    faqs = [("Ist die IVL enthalten?","Ja. NZ$117 in der App und NZ$123 im Web enthalten die Tourismusabgabe (IVL) von NZ$100."),
            ("Ist die App günstiger?","Ja. Die offizielle App kostet NZ$6 weniger als der Webantrag."),
            ("Wie lange ist die NZeTA gültig?","2 Jahre, mehrere Besuche, meist bis zu 3 Monate pro Aufenthalt.")]
    body = f"""{header()}
<main id="main" tabindex="-1"><div class="shell page">
<section class="card panel source-bar"><div>{pill("Verfügbar","green")}
<div class="big">117 NZ$ App / 123 NZ$ Web</div>
<div style="margin-top:8px">{checked_html(CHECKED, "Geprüft")}</div></div>
<div><a class="btn btn-primary" href="https://nzeta.immigration.govt.nz/" target="_blank" rel="noopener noreferrer">Offizielle Website {icon("external",15)}</a></div></section>
{ad("native")}
<div><div class="title-tag"><p class="overline blue">Neuseeland</p>
<div class="lang-row"><a class="btn btn-secondary" href="/posts/nzeta-ivl-total-cost-maths/" hreflang="en">EN</a>
<a class="btn btn-secondary active" href="/de/nzeta-kosten/" hreflang="de">DE</a></div></div>
<h1>NZeTA Kosten: 117 NZ$ App, 123 NZ$ Web</h1>
<p class="post-meta">Geprüft: 27. Dezember 2026 · Quelle: Immigration New Zealand</p></div>
<div class="two-col"><section class="card panel"><div class="section-head"><h2>Gebühren</h2></div>
<dl class="facts"><div><dt>App-Antrag</dt><dd>17 NZ$</dd></div>
<div><dt>Web-Antrag</dt><dd>23 NZ$</dd></div>
<div><dt>Tourismusabgabe (IVL)</dt><dd>100 NZ$</dd></div></dl></section>
<section class="card panel"><div class="section-head"><h2>Familienkosten</h2></div>
<dl class="facts"><div><dt>Reisende</dt><dd>App / Web</dd></div>
<div><dt>1</dt><dd>117 NZ$ / 123 NZ$</dd></div>
<div><dt>2</dt><dd>234 NZ$ / 246 NZ$</dd></div>
<div><dt>4</dt><dd>468 NZ$ / 492 NZ$</dd></div></dl></section></div>
<section class="card panel"><div class="section-head"><h2>Wer ist befreit?</h2></div>
<p>Neuseeländische und australische Staatsangehörige benötigen keine NZeTA. Die IVL-Befreiung hängt vom Reisestatus ab — prüfen Sie Ihren Pass auf der offiziellen Website. Auckland-Transit ohne Einreise zahlt keine IVL. Planen Sie 72 Stunden für die Bearbeitung ein.</p></section>
<section class="card panel"><div class="section-head"><h2>Antrag</h2></div>
<ol class="steps"><li><span class="n">1</span>Berechtigung prüfen.</li>
<li><span class="n">2</span>Offizielle App oder Website öffnen.</li>
<li><span class="n">3</span>Gebühr und Bestätigung prüfen.</li></ol></section>
{faq_block(faqs, "Häufige Fragen")}
<div class="card panel related-row"><a class="btn btn-primary" href="/checker/">Website prüfen</a>
<a class="btn btn-secondary" href="/fee-calculator/">Gebührenrechner</a></div>
{ad("page-top")}
</div></main>
{footer()}"""
    return head("NZeTA Kosten: 117 NZ$ App oder 123 NZ$ Web (IVL inklusive)",
        "NZeTA Gebühren 2026: 17 NZ$ in der offiziellen App oder 23 NZ$ im Web, plus 100 NZ$ IVL. Gesamt 117 NZ$ oder 123 NZ$ pro Person. Geprüft 27. Dez 2026.",
        "/de/nzeta-kosten/", faq_schema(faqs), lang="de", hreflang=hreflang) + body

def page_about():
    body = f"""{header("/about/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Trust</p><h1>About</h1></div>
<section class="card panel"><div class="section-head"><h2>Independent. Not a government website.</h2></div>
<p>Real fee. Official link. Before you pay.</p></section>
<section class="card panel"><div class="section-head"><h2>How we check</h2></div>
<p>We compare exact hostnames against listed government sources. An official hostname does not verify an individual page, payment, or application. Every fee carries a checked date; when an official source changes, its current guidance takes priority over the snapshot.</p>
<a class="small-link" href="/status-board/">Sources {icon("arrow",16)}</a></section>
<section class="card panel"><div class="section-head"><h2>Corrections</h2></div>
<p>When a rule changes, we update the post and say what changed. Unverifiable details are omitted, not guessed.</p></section>
</div></main>
{footer()}"""
    return head("About — Travel Rules Wire",
        "Travel Rules Wire is an independent, dated change-log for travel authorizations and arrival forms. Not a government site, never files applications.",
        "/about/") + body
def page_privacy():
    body = f"""{header("/privacy/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Trust</p><h1>Privacy</h1></div>
<section class="card panel"><div class="section-head"><h2>Independent. Not a government website.</h2></div>
<p>Runs in your browser. Nothing stored.</p></section>
<section class="card panel"><div class="section-head"><h2>What stays here</h2></div>
<p>Checker addresses, calculator amounts and filters are held in session memory only. Saved articles live in your browser's local storage on this device. We never ask for passport details, travel documents or payment information. Official sites have their own privacy policies. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p></section>
</div></main>
{footer()}"""
    return head("Privacy — Travel Rules Wire",
        "Travel Rules Wire collects no personal data: no accounts, no applications, the checker and search run in your browser.",
        "/privacy/") + body
def page_saved():
    body = f"""{header("/saved/")}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">Your device</p><h1>Saved articles</h1></div>
<p class="empty-note" id="saved-empty">You haven't saved anything yet — tap Save on any post.</p>
<div class="post-grid" id="saved-list"></div>
</div></main>
{footer()}"""
    return head("Saved articles — Travel Rules Wire",
        "The Travel Rules Wire posts you saved on this device. Saves live only in your browser.",
        "/saved/", noindex=True) + body
def page_404():
    body = f"""{header()}
<main id="main" tabindex="-1"><div class="shell page">
<div><p class="overline blue">404</p><h1>Page not found</h1></div>
<div><a class="btn btn-primary" href="/checker/">Check a site {icon("arrow",17)}</a></div>
</div></main>
{footer()}"""
    return head("Page not found — Travel Rules Wire",
        "That page does not exist. Start from the Travel Rules Wire home page or check a site address.",
        "/404.html", noindex=True) + body

LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Travel Rules Wire">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0B3D75"/><stop offset=".55" stop-color="#06264D"/><stop offset="1" stop-color="#041A36"/>
    </linearGradient>
    <linearGradient id="wire" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#38D6F5"/><stop offset="1" stop-color="#2EE6A8"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="15" fill="url(#bg)"/>
  <rect x="1.5" y="1.5" width="61" height="61" rx="13.5" fill="none" stroke="#2E7CD6" stroke-opacity=".45" stroke-width="1.5"/>
  <path d="M32 9.5 48.5 15.5v14c0 11.5-6.8 19.4-16.5 25C22.3 48.9 15.5 41 15.5 29.5v-14Z" fill="#0A3563" stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round"/>
  <path d="M21.5 34h5.2l3.4-8.2 5 12.6 3.2-4.4h4.2" fill="none" stroke="url(#wire)" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="48.5" cy="15.5" r="4.6" fill="#2EE6A8" stroke="#06264D" stroke-width="2.4"/>
</svg>
"""
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    mode = "wb" if isinstance(content, bytes) else "w"
    with open(full, mode, **({} if mode == "wb" else {"encoding": "utf-8"})) as f:
        f.write(content)
    return path
def make_icons():
    from PIL import Image, ImageDraw
    def draw(size):
        from PIL import ImageDraw as ID
        SS = 4  # supersample for smooth edges
        S = size * SS
        s = S / 64.0
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ID.Draw(img)
        # vertical-ish gradient background clipped to squircle
        grad = Image.new("RGBA", (S, S))
        gd = ID.Draw(grad)
        for y in range(S):
            t = y / max(1, S - 1)
            gd.line([(0, y), (S, y)], fill=(int(11 - 7*t), int(61 - 35*t), int(117 - 63*t), 255))
        mask = Image.new("L", (S, S), 0)
        ID.Draw(mask).rounded_rectangle([0, 0, S-1, S-1], radius=15*s, fill=255)
        img.paste(grad, (0, 0), mask)
        d = ID.Draw(img)
        d.rounded_rectangle([1.5*s, 1.5*s, S-1.5*s, S-1.5*s], radius=13.5*s, outline=(46,124,214,115), width=max(1,int(1.5*s)))
        shield = [(32,9.5),(48.5,15.5),(48.5,29.5),(46,40),(32,54.5),(18,40),(15.5,29.5),(15.5,15.5)]
        d.polygon([(x*s, y*s) for x, y in shield], fill=(10,53,99,255))
        d.line([(x*s, y*s) for x, y in shield + [shield[0]]], fill=(255,255,255,255), width=max(2,int(4*s)), joint="curve")
        pts = [(21.5,34),(26.7,34),(30.1,25.8),(35.1,38.4),(38.3,34),(42.5,34)]
        d.line([(x*s, y*s) for x, y in pts], fill=(56,214,245,255), width=max(2,int(4.2*s)), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = 2.1*s
            d.ellipse([x*s-r, y*s-r, x*s+r, y*s+r], fill=(46,230,168,255))
        cx, cy, r = 48.5*s, 15.5*s, 4.6*s
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(46,230,168,255), outline=(6,38,77,255), width=max(1,int(2.4*s)))
        return img.resize((size, size), Image.LANCZOS)
    for name, size in [("favicon-16.png",16),("favicon-32.png",32),("favicon-48.png",48),
                       ("apple-touch-icon.png",180),("icon-192.png",192),("icon-512.png",512),("logo.png",512)]:
        draw(size).save(os.path.join(ROOT, name))
    draw(48).save(os.path.join(ROOT, "favicon.ico"), sizes=[(16,16),(32,32),(48,48)])
    # maskable with safe zone
    base = Image.new("RGBA", (512,512), (6,38,77,255))
    inner = draw(384); base.paste(inner, (64,64), inner)
    base.save(os.path.join(ROOT, "maskable-512.png"))
    # OG 1200x630
    og = Image.new("RGB", (1200,630), (6,38,77))
    d = ImageDraw.Draw(og)
    for x in range(0,1200,4):
        t = x/1200
        d.line([(x,0),(x,630)], fill=(int(6+20*t), int(38+45*t), int(77+70*t)))
    try:
        from PIL import ImageFont
        bold = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 76)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    except Exception:
        bold = small = None
    logo = draw(96); og.paste(logo, (72,72), logo)
    d.text((190,96), "Travel Rules Wire", font=small, fill=(255,255,255))
    d.text((72,240), "Real fee. Official link.", font=bold, fill=(255,255,255))
    d.text((72,335), "Before you pay.", font=bold, fill=(138,197,255))
    d.text((72,480), "ETIAS planned Apr-Jun 2027  ·  UK ETA £20  ·  ESTA $40.62  ·  NZeTA NZ$117", font=small, fill=(210,228,245))
    os.makedirs(os.path.join(ROOT,"assets"), exist_ok=True)
    og.save(os.path.join(ROOT,"assets","og.png"))
    og.save(os.path.join(ROOT,"og-image.png"))

def main():
    urls = []
    def emit(path, content, url):
        write(path, content); urls.append(url)
    emit("index.html", page_home(), "/")
    emit("checker/index.html", page_checker(), "/checker/")
    emit("fee-calculator/index.html", page_calculator(), "/fee-calculator/")
    emit("paid-a-middleman/index.html", page_middleman(), "/paid-a-middleman/")
    emit("status-board/index.html", page_board(), "/status-board/")
    emit("etias-vs-esta-vs-uk-eta-vs-canada-eta/index.html", page_compare(), "/etias-vs-esta-vs-uk-eta-vs-canada-eta/")
    emit("posts/index.html", page_posts(), "/posts/")
    for p in POSTS:
        emit(f'posts/{p["slug"]}/index.html', page_post(p), f'/posts/{p["slug"]}/')
    for slug in CATEGORIES:
        emit(f"category/{slug}/index.html", page_category(slug), f"/category/{slug}/")
    emit("de/nzeta-kosten/index.html", page_german(), "/de/nzeta-kosten/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("saved/index.html", page_saved())
    write("404.html", page_404())
    write("logo.svg", LOGO_SVG); write("favicon.svg", LOGO_SVG)
    make_icons()
    write("site.webmanifest", json.dumps({
        "name":"Travel Rules Wire","short_name":"Travel Rules Wire","start_url":"/",
        "display":"standalone","background_color":"#06264D","theme_color":"#06264D",
        "icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},
                 {"src":"/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},
                 {"src":"/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}, indent=1))
    idx = [{"title":post_title(p),"desc":us(p["desc"]),"url":f'/posts/{p["slug"]}/',
            "date_label":p["date_label"],"text":" ".join(us(t) for _,t in p["body"])} for p in POSTS]
    write("search-index.json", json.dumps(idx, ensure_ascii=False, indent=1))
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-28</lastmod></url>\n' for u in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n\n/assets/css/*\n  Cache-Control: public, max-age=3600\n\n/assets/js/*\n  Cache-Control: public, max-age=3600\n\n/*.png\n  Cache-Control: public, max-age=604800\n\n/*.svg\n  Cache-Control: public, max-age=604800\n\n/*.ico\n  Cache-Control: public, max-age=604800\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    llms = ["# Travel Rules Wire", "", "> Real fee. Official link. Before you pay. Independent, not a government website.", "",
      "## Key pages",
      f"- [NZeTA cost: NZ$117 app or NZ$123 web, IVL included]({BASE}/posts/nzeta-ivl-total-cost-maths/)",
      f"- [NZeTA Kosten: 117 NZ$ App oder 123 NZ$ Web, IVL inklusive]({BASE}/de/nzeta-kosten/)",
      f"- [ETIAS start date: planned Apr-Jun 2027, not live yet]({BASE}/posts/etias-no-start-date-december-2026/)",
      f"- [ETIAS fee is \u20ac20, not \u20ac7]({BASE}/posts/etias-fee-20-euros-not-7/)",
      f"- [Official-site checker: is this ETA site real?]({BASE}/checker/)",
      f"- [ETA fee calculator: family total]({BASE}/fee-calculator/)",
      f"- [ETIAS vs ESTA vs UK ETA vs Canada eTA]({BASE}/etias-vs-esta-vs-uk-eta-vs-canada-eta/)",
      "", "## All pages"]
    for u in urls:
        llms.append(f"- {BASE}{u}")
    write("llms.txt", "\n".join(llms) + "\n")
    print(f"Built {len(urls)} sitemap pages + saved + 404, {len(POSTS)} posts")

if __name__ == "__main__":
    main()
