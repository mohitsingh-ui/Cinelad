#!/usr/bin/env python3
"""Generates the Cinelad static site (plain HTML) into the repo folder."""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/repo"

# ------------------------------------------------------------------ icons
P = {
 "clapper": '<path d="M4 11h16v8a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"/><path d="M4 11 3.2 7.2a1 1 0 0 1 .8-1.2l13.7-2.9a1 1 0 0 1 1.2.8L19.6 7"/><path d="m8 5.4 2.4 3.6M13 4.3l2.4 3.6"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.5a6.5 6.5 0 0 1 3.5 5.5"/>',
 "book": '<path d="M12 6.5C10 5 7 4.5 3 5v13c4-.5 7 0 9 1.5 2-1.5 5-2 9-1.5V5c-4-.5-7 0-9 1.5z"/><path d="M12 6.5v13"/>',
 "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-7"/><path d="M16 7h4v4"/>',
 "flame": '<path d="M12 22c-4 0-7-2.8-7-6.8 0-3 1.5-5 3-6.2.2 1.7 1 3 2 3.5C9.6 8 11 4.6 14 2.5c-.3 3.4 1.2 5.3 2.7 7 1.4 1.5 2.3 3.2 2.3 5.7 0 4-3 6.8-7 6.8z"/>',
 "package": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8M7.5 5.5l9 5"/>',
 "check": '<path d="M5 12.5 10 17 19 7"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2M9 15l-3-3"/><path d="M14.5 4.5C17 2 21 3 21 3s1 4-1.5 6.5L12 17l-5-5z"/><circle cx="15" cy="9" r="1.5"/>',
 "heart": '<path d="M12 20s-7-4.4-9.3-9C1.2 7.9 3 4.5 6.5 4.5c2 0 3.5 1.2 5.5 3.5 2-2.3 3.5-3.5 5.5-3.5 3.5 0 5.3 3.4 3.8 6.5C19 15.6 12 20 12 20z"/>',
 "comment": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-5A8 8 0 1 1 21 12z"/>',
 "share": '<path d="M22 3 11 14"/><path d="m22 3-7 19-4-8-8-4z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "crown": '<path d="M3 18h18"/><path d="M4 18 3 7l5 4 4-6 4 6 5-4-1 11"/>',
 "key": '<circle cx="15" cy="9" r="4"/><path d="M12 12 3 21M6 18l2 2M8 16l2 2"/>',
 "camera": '<path d="M3 8a2 2 0 0 1 2-2h2l2-2h6l2 2h2a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><circle cx="12" cy="13" r="4"/>',
 "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
 "music": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
 "refresh": '<path d="M3 12a9 9 0 0 1 15-6.7L21 8M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-15 6.7L3 16M3 21v-5h5"/>',
 "sparkle": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 "play": '<path d="M7 4v16l13-8z"/>',
 "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>',
 "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
 "facebook": '<path d="M15 3h-2a4 4 0 0 0-4 4v3H7v4h2v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/>',
 "x": '<path d="M4 4l16 16M20 4 4 20"/>',
 "rupee": '<path d="M6 4h12M6 9h12M9 4c4 0 6 1.5 6 4.5S13 13 9 13H7l8 8"/>',
}
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1 1 2 1.3 2.3 1.4.3.2.5.1.6 0l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg>'
def I(name, fill=False):
    if name == "play" or fill:
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{P[name]}</svg>'
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">'
NAV = [("index.html","Home"),("services.html","Services"),("work.html","Work"),("pricing.html","Pricing"),("about.html","About"),("contact.html","Contact")]
WA_LINK = "https://wa.me/919899591626?text=Hi%20Cinelad%2C%20I%27d%20like%20to%20discuss%20content%20for%20my%20brand."

def head(title, desc, page, robots="index,follow"):
    canon = "https://www.cinelad.com/" + ("" if page == "index.html" else page)
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="noir">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#050505">
<link rel="canonical" href="{canon}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://i.ytimg.com/vi/MTbjsB1zDog/hqdefault.jpg"><meta name="twitter:card" content="summary_large_image">
<script>try{{var t=localStorage.getItem('cinelad-theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<link rel="preconnect" href="https://i.ytimg.com">
{FONTS}
<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"Cinelad","slogan":"Content That Converts","url":"https://www.cinelad.com/","telephone":"+91-98995-91626","email":"info.cinelad@gmail.com","address":{{"@type":"PostalAddress","addressLocality":"Naraina, New Delhi","addressCountry":"IN"}},"sameAs":["https://instagram.com/Cinelad01","https://linkedin.com/company/cinelad","https://facebook.com/cinelad","https://twitter.com/cinelad"]}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<div class="cursor-glow" aria-hidden="true"></div>
{header(page)}
<main id="main">
'''

AC = ' aria-current="page"'
def header(page):
    links = "".join(f'<a href="{h}"{AC if h==page else ""}>{t}</a>' for h,t in NAV)
    mob = "".join(f'<a href="{h}"{AC if h==page else ""}>{t}<span>→</span></a>' for h,t in NAV)
    return f'''<header class="nav" id="nav">
  <div class="wrap nav__in">
    <a href="index.html" class="logo" aria-label="Cinelad home">CINELAD<span class="logo__dot"></span></a>
    <nav class="nav__links" aria-label="Primary">{links}</nav>
    <div class="nav__right">
      <div class="theme" id="theme">
        <button class="theme__btn" id="themeBtn" aria-haspopup="true" aria-expanded="false" aria-label="Change colour theme"><span class="theme__swatch"></span></button>
        <div class="theme__menu" role="menu">
          <p class="theme__title">Choose a look</p>
          <button role="menuitemradio" data-set-theme="noir"><i style="--a:#050505;--b:#e8302d"></i>Noir<small>Black · Red</small></button>
          <button role="menuitemradio" data-set-theme="ivory"><i style="--a:#f8f5f0;--b:#d4161f"></i>Ivory<small>White · Red</small></button>
          <button role="menuitemradio" data-set-theme="mono"><i style="--a:#000;--b:#fff"></i>Mono<small>Black · White</small></button>
          <button role="menuitemradio" data-set-theme="paper"><i style="--a:#fff;--b:#000"></i>Paper<small>White · Black</small></button>
        </div>
      </div>
      <a href="contact.html" class="btn btn--accent btn--sm nav__cta">Book a free call</a>
      <button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
    </div>
  </div>
  <div class="mobile">{mob}<a href="tel:+919899591626" class="btn btn--accent btn--lg">{I("phone")} Call +91 98995 91626</a></div>
</header>'''

def footer():
    return f'''</main>
<footer class="footer">
  <div class="wrap">
    <div class="footer__cta">
      <div><p class="eyebrow"><span class="rec"></span>Now booking new brands</p><h2 class="h2">Ready when <span class="serif red">you are.</span></h2></div>
      <div class="ctas" style="margin:0"><a href="pricing.html" class="btn btn--accent btn--lg">See plans</a><a href="{WA_LINK}" target="_blank" rel="noopener" class="btn btn--outline btn--lg">{WA} WhatsApp us</a></div>
    </div>
    <div class="footer__big" aria-hidden="true">CINELAD<span class="logo__dot"></span></div>
    <div class="footer__grid">
      <div>
        <p class="footer__tag"><b style="color:var(--text)">Content That Converts.</b><br>Reels, UGC and social media management from New Delhi, for brands across India.</p>
        <div class="socials">
          <a href="https://instagram.com/Cinelad01" target="_blank" rel="noopener" aria-label="Instagram">{I("instagram")}</a>
          <a href="https://linkedin.com/company/cinelad" target="_blank" rel="noopener" aria-label="LinkedIn">{I("linkedin")}</a>
          <a href="https://facebook.com/cinelad" target="_blank" rel="noopener" aria-label="Facebook">{I("facebook")}</a>
          <a href="https://twitter.com/cinelad" target="_blank" rel="noopener" aria-label="X / Twitter">{I("x")}</a>
        </div>
      </div>
      <nav aria-label="Company"><h4>Studio</h4><a href="about.html">About us</a><a href="work.html">Our work</a><a href="pricing.html">Pricing</a><a href="contact.html">Contact</a></nav>
      <nav aria-label="Services"><h4>Services</h4><a href="services.html#reels">Social media reels</a><a href="services.html#ugc">UGC content</a><a href="services.html#story">Brand storytelling</a><a href="services.html#strategy">Strategy</a><a href="services.html#viral">Viral campaigns</a><a href="services.html#monthly">Monthly packages</a></nav>
      <nav aria-label="Contact"><h4>Contact</h4><a href="tel:+919899591626">+91 98995 91626</a><a href="mailto:info.cinelad@gmail.com">info.cinelad@gmail.com</a><span style="color:var(--muted)">Naraina, New Delhi</span></nav>
    </div>
    <div class="footer__base"><span>© <span data-year>2026</span> Cinelad. All rights reserved.</span><span><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a></span></div>
  </div>
</footer>
<a class="wa-float" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA}</a>
<div class="actionbar" aria-label="Quick actions">
  <a href="tel:+919899591626">{I("phone")}Call</a>
  <a class="wa" href="{WA_LINK}" target="_blank" rel="noopener">{WA}Chat</a>
  <a href="contact.html" class="actionbar__main">Book a free call</a>
</div>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Video player" hidden>
  <button class="lightbox__close" id="lbClose" aria-label="Close video">✕</button>
  <div class="lightbox__frame" id="lbFrame"></div>
</div>
<script src="js/main.js" defer></script>
</body>
</html>
'''

# ------------------------------------------------------------------ shared blocks
SERVICES = [
 ("reels","clapper","Social Media Reels","Scroll-stopping reels that grab attention in the first second and keep people watching to the end.",["Hook-first scripts","Shoot, edit & captions","Trending audio"],"Most booked"),
 ("ugc","users","UGC Content Creation","Authentic, creator-style videos that feel like a real customer's recommendation, and convert like one.",["Real creators on camera","Testimonial & unboxing styles","Ad-ready cuts"],""),
 ("story","book","Brand Storytelling","Narratives that give your brand a face and a voice, so people remember you long after the video ends.",["Founder & behind-the-scenes","Mini-series formats","Emotional, human angles"],""),
 ("strategy","chart","Social Media Strategy","Data-led plans that tell you what to post, when, and why, across every platform that matters.",["Content pillars & calendar","Competitor research","Monthly insights"],""),
 ("viral","flame","Viral Campaign Creation","Trend-led ideas engineered for shares, saves and organic reach, not just views.",["Trend spotting","Shareable concepts","Launch & seeding plan"],""),
 ("monthly","package","Monthly Content Packages","A steady pipeline of fresh content every month, so your feed never goes quiet.",["5, 15 or 30 reels a month","One fixed monthly fee","Dedicated team"],""),
]
def service_cards():
    out = []
    for sid, ic, t, d, pts, tag in SERVICES:
        lis = "".join(f"<li>{p}</li>" for p in pts)
        tg = f'<span class="card__tag">{tag}</span>' if tag else ""
        out.append(f'''<article class="card reveal">{tg}
  <div class="icon-tile">{I(ic)}</div>
  <h3>{t}</h3><p>{d}</p><ul>{lis}</ul>
  <div class="card__btns"><a href="services.html#{sid}" class="btn btn--outline">Learn more</a><a href="contact.html" class="btn btn--accent">Get started</a></div>
</article>''')
    return '<div class="cards">' + "".join(out) + "</div>"

PLANS = [
 ("Starter","rocket","5 Reels","₹1,50,000","₹30,000 per reel","",["5 high-quality reels","Concept development","Professional editing","Trending audio integration","Basic optimisation"],"5 Reels — ₹1,50,000",False),
 ("Growth","crown","15 Reels","₹4,00,000","₹26,667 per reel","Save 11%",["15 high-quality reels","Premium concept development","Advanced editing & VFX","Custom audio integration","Multi-platform optimisation","Detailed analytics & insights","Priority support"],"15 Reels — ₹4,00,000",True),
 ("Scale","bolt","30 Reels","₹7,00,000","₹23,333 per reel","Save 22%",["30 high-quality reels","30-day content strategy","Advanced concept development","Professional editing & effects","Trending audio integration","Platform optimisation","Performance analytics"],"30 Reels — ₹7,00,000",False),
]
def plans():
    from urllib.parse import quote
    out = []
    for name, ic, cnt, price, per, save, feats, val, hot in PLANS:
        lis = "".join(f"<li>{f}</li>" for f in feats)
        sv = f'<span class="plan__save">{save}</span>' if save else ""
        badge = f'<span class="plan__badge">{I("star",True)} Most popular</span>' if hot else ""
        btn = "btn--accent" if hot else "btn--outline"
        out.append(f'''<div class="plan{' plan--hot' if hot else ''} reveal">{badge}
  <div class="plan__name"><span class="ic">{I(ic)}</span>{name}</div>
  <p class="plan__count">{cnt}</p>
  <p class="plan__price">{price}</p>
  <p class="plan__per">{per} {sv}</p>
  <ul>{lis}</ul>
  <a href="contact.html?plan={quote(val)}" class="btn {btn} btn--lg btn--block">Book {name}</a>
</div>''')
    return '<div class="plans">' + "".join(out) + "</div>" + f'''
<div class="assure">
  <span>{I("key")} You own 100% of the content</span>
  <span>{I("clock")} Delivered in 7–14 days</span>
  <span>{I("shield")} Prices in INR, no hidden fees</span>
  <span>{I("phone")} Free strategy call first</span>
</div>'''

QUOTES = [
 ("P","#e8302d","Priya Sharma","Founder, FitLife Studios","+400% engagement","Cinelad transformed our social media presence completely. Their UGC content increased our engagement by 400% and drove real conversions. The team understands trends like no one else!"),
 ("R","#7c3aed","Rahul Mehta","Marketing Head, TechFlow","Thousands of new followers","Working with Cinelad was a game-changer. Their reels went viral and brought us thousands of new followers. The ROI on their content packages is incredible."),
 ("S","#0ea5e9","Sneha Patel","Brand Manager, Glow Skincare","+250% sales","The authenticity of their UGC content is unmatched. Our customers trust the brand more, and our sales have increased by 250% since partnering with Cinelad."),
]
def testimonials():
    def q(hidden=False):
        s = ""
        for a,c,n,r,m,t in QUOTES:
            s += f'''<figure class="quote"{' aria-hidden="true"' if hidden else ''}><div class="quote__top"><span class="stars">★★★★★</span><span class="quote__metric">{m}</span></div>
<blockquote>“{t}”</blockquote><figcaption><span class="avatar" style="--c:{c}">{a}</span><span><b>{n}</b>{r}</span></figcaption></figure>'''
        return s
    # TESTIMONIALS — replace with real client quotes when you have them
    return f'<div class="quotes-wrap reveal"><div class="quotes">{q()}{q(True)}{q(True)}{q(True)}</div></div>'

def logos():
    return '<div class="logos"><p class="logos__label">Trusted by teams at</p><div class="marquee"><div class="marquee__track" data-logos></div></div></div>'

STEPS = [("target","Brief & Discovery","A free call to understand your brand, audience and goals.","Free call"),
         ("bulb","Content Strategy","Concepts, hooks and scripts, shared with you for approval.","You approve"),
         ("camera","Create & Produce","Our team shoots and edits with trending audio, captions and polish.","Production"),
         ("rocket","Launch & Optimise","Platform-ready delivery, then refinements based on real performance.","7–14 days")]
def timeline():
    s = ""
    for n,(ic,t,d,w) in enumerate(STEPS,1):
        s += f'<div class="tstep"><div class="tstep__ic">{I(ic)}<b>{n}</b></div><div><h3>{t}</h3><p>{d}</p><span class="when">{w}</span></div></div>'
    return f'<div class="timeline"><div class="timeline__rail"><i></i></div>{s}</div>'

def faq(items):
    return '<div class="faq__list">' + "".join(f"<details class=\"reveal\"><summary>{q}</summary><p>{a}</p></details>" for q,a in items) + "</div>"
FAQ_ALL = [
 ("How fast do you deliver?","Reels are typically delivered within 7–14 days, depending on the package and complexity. Monthly packages follow an agreed schedule, and you get exact dates during the brief."),
 ("Who owns the content?","You do. Once delivered, you can use the content indefinitely across all your marketing channels. Full usage rights are included."),
 ("What is UGC?","User-Generated Content: authentic, creator-style videos that show real experiences with a product. We produce UGC-style content that feels genuine and builds trust."),
 ("Does UGC work for my industry?","Yes. It works across e-commerce, SaaS, restaurants, fitness, automotive and more. We adapt the approach to match your industry and audience."),
 ("When will I see results?","Many clients see engagement move within the first week of posting. Bigger metrics like conversions and brand awareness typically improve within 30–60 days of consistent posting."),
 ("What's included in a package?","Concept development, scripting, filming, professional editing and platform-optimised delivery, plus content strategy advice and performance recommendations."),
 ("How do we get started?","Book a free call or send the form. We'll discuss your brand and goals, then propose a strategy and package that fits your budget."),
]
def help_card():
    return f'<a class="help-card" href="tel:+919899591626"><span class="ic">{I("phone")}</span><span><small>Prefer to talk? A real person answers.</small><b>+91 98995 91626</b></span></a>'

def cta_band(title='Let\'s make your brand <span class="serif red">impossible to scroll past.</span>', sub="Book a free 20-minute strategy call. We'll share ideas for your brand, not a sales script."):
    return f'''<section class="section section--tight"><div class="wrap"><div class="cta-band reveal">
  <p class="eyebrow"><span class="rec"></span>Limited production slots each month</p>
  <h2 class="h2">{title}</h2>
  <p class="lead">{sub}</p>
  <div class="ctas"><a href="contact.html" class="btn btn--accent btn--lg">Book a free call {I("arrow")}</a><a href="pricing.html" class="btn btn--outline btn--lg">Compare plans</a></div>
  <div class="assure"><span>{I("key")} 100% content ownership</span><span>{I("clock")} 7–14 day delivery</span><span>{I("shield")} Trusted by Honda, Samsung &amp; more</span></div>
</div></div></section>'''

def phone(id_, ui=True, cls="", play=True):
    side = f'''<div class="phone__ui">
  <div class="phone__top"><span class="live"><span class="rec" style="background:#fff"></span>LIVE</span><span data-tick="128400" data-step="90"></span></div>
  <div class="phone__side"><div class="liked">{I("heart",True)}<span data-tick="24800" data-step="25"></span></div><div>{I("comment")}<span data-tick="1320" data-step="4"></span></div><div>{I("share")}<span data-tick="3100" data-step="9"></span></div></div>
  <div class="phone__cap"><b>@cinelad01</b>Content that stops the scroll 🎬 #reels #ugc</div>
</div><div class="hearts"></div>''' if ui else ""
    pl = '<span class="phone__play"></span>' if play else ""
    return f'''<button class="phone {cls}" data-video="{id_}" aria-label="Play reel"><span class="phone__screen"><span class="phone__notch"></span><img src="https://i.ytimg.com/vi/{id_}/hqdefault.jpg" alt="" width="480" height="360">{side}{pl}</span></button>'''

def chart_panel(title="Engagement after switching to Cinelad UGC", big="400", note="Illustration based on a client's reported result (FitLife Studios)."):
    return f'''<div class="panel panel--glow" data-io>
  <div class="chart-top"><div><small>{title}</small><div class="big-num"><span data-count="{big}">{big}</span><sup>%</sup></div></div><span class="pill">{I("chart")} Engagement lift</span></div>
  <svg class="chart" viewBox="0 0 600 260" role="img" aria-label="Line chart: engagement rising sharply after working with Cinelad">
    <defs><linearGradient id="areaGrad" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="var(--accent)" stop-opacity=".35"/><stop offset="1" stop-color="var(--accent)" stop-opacity="0"/></linearGradient></defs>
    <line class="gridline" x1="0" x2="600" y1="60" y2="60"/><line class="gridline" x1="0" x2="600" y1="130" y2="130"/><line class="gridline" x1="0" x2="600" y1="200" y2="200"/>
    <path class="line line--before" d="M0 215 L100 212 L200 214 L300 208 L400 210 L500 206 L600 207"/>
    <path class="area" d="M0 215 L100 205 L200 185 L300 150 L400 110 L500 70 L600 30 L600 240 L0 240Z"/>
    <path class="line" d="M0 215 L100 205 L200 185 L300 150 L400 110 L500 70 L600 30"/>
    <circle class="dot" cx="600" cy="30" r="7"/>
    <text class="lbl" x="0" y="256">Month 1</text><text class="lbl" x="270" y="256">Month 3</text><text class="lbl" x="545" y="256">Month 6</text>
  </svg>
  <div class="legend"><span><i></i>With Cinelad</span><span><i class="b"></i>Before</span></div>
  <p style="color:var(--muted);font-size:12px;margin:14px 0 0">{note}</p>
</div>'''

def minis():
    return f'''<div class="minis">
  <div class="mini reveal" data-io><div><div class="ic">{I("rupee")}</div><b><span data-count="250">250</span><small>%</small></b><p>Sales growth reported by a skincare brand</p></div><div class="bar"><i style="--w:85%"></i></div></div>
  <div class="mini reveal" data-io><div><div class="ic">{I("clock")}</div><b>7–<span data-count="14">14</span><small>days</small></b><p>From approved brief to delivered reels</p></div><div class="bar"><i style="--w:60%"></i></div></div>
  <div class="mini reveal" data-io><div><div class="ic">{I("crown")}</div><b><span data-count="8">8</span><small>+</small></b><p>National brands including Honda &amp; Samsung</p></div><div class="bar"><i style="--w:70%"></i></div></div>
  <div class="mini reveal" data-io><div><div class="ic">{I("key")}</div><b><span data-count="100">100</span><small>%</small></b><p>Usage rights: everything we make is yours</p></div><div class="bar"><i style="--w:100%"></i></div></div>
</div>'''

def write(name, html):
    with open(os.path.join(OUT, name), "w") as f: f.write(html)

# ================================================================== HOME
home = head("Cinelad — Reels, UGC & Social Media Content Studio | New Delhi",
 "Cinelad makes scroll-stopping reels, UGC and social media campaigns for brands like Honda, Samsung and Maruti Suzuki. Delivered in 7–14 days.", "index.html")
home += f'''
<section class="hero grain">
  <div class="wrap hero__in">
    <div>
      <div class="badge-row reveal"><span class="avatars"><span style="--c:#e8302d">H</span><span style="--c:#1d4ed8">S</span><span style="--c:#0f766e">M</span><span style="--c:#7c3aed">+5</span></span><span>Trusted by <b>Honda, Samsung &amp; Maruti Suzuki</b></span></div>
      <h1 class="h1 split-words">Content that<br><span class="rotator serif red"><span>stops the scroll.</span><span>sells.</span><span>goes viral.</span><span>builds trust.</span></span></h1>
      <p class="lead reveal">We plan, shoot and edit reels and UGC that make people stop, watch and buy. One studio, from the first idea to the final cut.</p>
      <div class="ctas reveal">
        <a href="pricing.html" class="btn btn--accent btn--lg">See plans &amp; pricing {I("arrow")}</a>
        <a href="work.html" class="btn btn--outline btn--lg">{I("play")} Watch our work</a>
      </div>
      <div class="hero__trust reveal"><span>{I("key")} 100% content ownership</span><span>{I("clock")} 7–14 day delivery</span><span>{I("pin")} New Delhi studio</span></div>
    </div>
    <div class="stage reveal">
      {phone("xkUJaPKz3us", ui=False, cls="phone--a")}
      {phone("MTbjsB1zDog", ui=True, cls="phone--b", play=False)}
      {phone("2mKusUywrlA", ui=False, cls="phone--c")}
      <div class="float-card float-card--1"><span class="ic">{I("chart")}</span><span><b>+400%</b>engagement lift</span></div>
      <div class="float-card float-card--2"><span class="ic">{I("check")}</span><span><b>Reel delivered</b>in 7–14 days</span></div>
    </div>
  </div>
  {logos()}
</section>

<section class="section" id="services">
  <div class="wrap">
    <div class="head head--center">
      <p class="eyebrow">What we do</p>
      <h2 class="h2 split-words">Content so good, even your competitors might <span class="neon">double&#8209;tap</span></h2>
      <p class="lead reveal">Our content can be relatable, funny, eye-catching, jaw-dropping, informative and oddly wholesome at times, all while advertising your products to a community we build.</p>
    </div>
    {service_cards()}
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="head">
      <div><p class="eyebrow">Proof, not promises</p><h2 class="h2 split-words">Numbers our clients <span class="serif red">talk about.</span></h2></div>
      <p class="lead reveal">Good content isn't just pretty. It moves the metrics that matter to your business.</p>
    </div>
    <div class="results">{chart_panel()}{minis()}</div>
  </div>
</section>

<section class="section" id="work">
  <div class="wrap">
    <div class="head">
      <div><p class="eyebrow">Selected work</p><h2 class="h2 split-words">Reels that earn the <span class="serif red">double&#8209;tap.</span></h2></div>
      <div><p class="lead reveal" style="margin-bottom:18px">Tap any reel to watch it right here, no app needed.</p><a class="link-arrow" href="work.html">View all work {I("arrow")}</a></div>
    </div>
    <div class="reels" data-reels></div>
  </div>
</section>

<section class="section section--alt" id="process">
  <div class="wrap">
    <div class="head head--center"><p class="eyebrow">How we work</p><h2 class="h2 split-words">Four steps. <span class="serif red">Zero guesswork.</span></h2><p class="lead reveal">You always know what's happening, what's next and when it lands.</p></div>
    {timeline()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head head--center"><p class="eyebrow">Why Cinelad</p><h2 class="h2 split-words">Why brands <span class="serif red">trust us.</span></h2></div>
    <div class="bento">
      <div class="feat reveal"><div class="ic">{I("users")}</div><h3>One team, end to end</h3><p>Strategy, scripts, shoot, edit and delivery under one roof. No juggling freelancers.</p></div>
      <div class="feat reveal"><div class="ic">{I("target")}</div><h3>Made for the algorithm</h3><p>Hook in the first second, trending audio, captions and formats built for each platform.</p></div>
      <div class="feat reveal"><div class="ic">{I("key")}</div><h3>Yours forever</h3><p>Full usage rights on everything we create for you, on every channel, with no expiry.</p></div>
      <div class="feat reveal"><div class="ic">{I("clock")}</div><h3>Fast, fixed timelines</h3><p>Reels typically delivered in 7–14 days, with dates agreed upfront in your brief.</p></div>
      <div class="feat reveal"><div class="ic">{I("chart")}</div><h3>Backed by data</h3><p>Analytics and insights on Growth and Scale plans, so every month gets better.</p></div>
      <div class="feat reveal"><div class="ic">{I("crown")}</div><h3>Proven with big brands</h3><p>Trusted by Honda, Samsung, Maruti Suzuki, Piaggio, IDBI Federal and more.</p></div>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap"><div class="head head--center"><p class="eyebrow">Client words</p><h2 class="h2 split-words">Don't take our word <span class="serif red">for it.</span></h2></div></div>
  {testimonials()}
</section>

<section class="section" id="pricing">
  <div class="wrap">
    <div class="head head--center"><p class="eyebrow">Packages</p><h2 class="h2 split-words">Clear pricing. <span class="serif red">No surprises.</span></h2><p class="lead reveal">Every package includes concept, scripting, production, editing and platform-ready delivery.</p></div>
    {plans()}
    <p class="center" style="margin-top:30px"><a class="link-arrow" href="pricing.html">Compare plans side by side, or take the 30-second plan quiz {I("arrow")}</a></p>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap faq">
    <div class="faq__head"><p class="eyebrow">FAQ</p><h2 class="h2">Good <span class="serif red">questions.</span></h2><p class="lead">Everything you need to know before we start.</p>{help_card()}</div>
    {faq(FAQ_ALL[:6])}
  </div>
</section>
{cta_band()}
{footer()}'''
write("index.html", home)

# ================================================================== SERVICES
def svc_visual(kind):
    if kind == "reels":
        return f'<div class="svc-visual" data-io>{phone("MTbjsB1zDog", ui=True, play=False)}<div class="float-card float-card--2" style="right:8%;top:12%"><span class="ic">{I("eye")}</span><span><b>Hook: 1 sec</b>held to the end</span></div></div>'
    if kind == "ugc":
        return f'''<div class="svc-visual" data-io><div class="ugc">{phone("2mKusUywrlA", ui=False)}
<div class="bubble bubble--1"><b>@riya.k</b>Okay I need this now 😍</div>
<div class="bubble bubble--2"><b>@arjun_m</b>Ordered after watching. Worth it!</div>
<div class="bubble bubble--3"><b>★★★★★</b>Feels like a friend's recommendation</div></div></div>'''
    if kind == "story":
        ids = ["MTbjsB1zDog","xkUJaPKz3us","2mKusUywrlA","MTbjsB1zDog"]
        lab = ["Hook","Problem","Story","Payoff"]
        fr = "".join(f'<div class="frame"><img src="https://i.ytimg.com/vi/{i}/hqdefault.jpg" alt="" loading="lazy"><span>{n+1} · {l}</span></div>' for n,(i,l) in enumerate(zip(ids,lab)))
        return f'<div class="svc-visual" data-io><div class="story">{fr}<div class="story__strip">Scene 1<i></i>Final cut</div></div></div>'
    if kind == "strategy":
        cells = "".join(f'<span class="d">{d}</span>' for d in "MTWTFSS")
        plan = {2:"#e8302d",4:"#7c3aed",6:"#0ea5e9",9:"#e8302d",11:"#16a34a",13:"#7c3aed",16:"#e8302d",18:"#0ea5e9",20:"#16a34a",23:"#e8302d",25:"#7c3aed",27:"#0ea5e9"}
        for d in range(1,29):
            if d in plan: cells += f'<span class="p" style="--c:{plan[d]};--dl:{d*0.05:.2f}s">{d}</span>'
            else: cells += f"<span>{d}</span>"
        return f'''<div class="svc-visual" data-io><div class="cal"><div class="cal__head">Content calendar<small>12 posts planned</small></div><div class="cal__grid">{cells}</div>
<div class="cal__legend"><span><i style="--c:#e8302d"></i>Reels</span><span><i style="--c:#7c3aed"></i>UGC</span><span><i style="--c:#0ea5e9"></i>Stories</span><span><i style="--c:#16a34a"></i>Trends</span></div></div></div>'''
    if kind == "viral":
        return f'''<div class="svc-visual" data-io><div class="viral">{chart_panel("Reach as a campaign takes off","400","Illustration of how organic reach compounds when a reel is shared.")}
<div class="counters"><div><b data-tick="48200" data-step="120"></b><small>Shares</small></div><div><b data-tick="91500" data-step="200"></b><small>Saves</small></div><div><b data-tick="1200000" data-step="2400"></b><small>Reach</small></div></div></div></div>'''
    if kind == "monthly":
        items = [("calendar","Week 1","Strategy & scripts approved"),("camera","Week 2","Shoot days"),("scissors","Week 3","Editing & captions"),("rocket","Week 4","Delivery, posting & insights")]
        s = "".join(f'<div class="stack__item"><span class="ic">{I(i)}</span><span><b>{a}</b><small>{b}</small></span><span class="tick">{I("check")}</span></div>' for i,a,b in items)
        return f'<div class="svc-visual" data-io><div class="stack">{s}</div></div>'

DETAIL = {
 "reels": ("Short-form video that grabs attention in the first second and holds it to the end.",["Concept & hook writing","Script & shot list","Professional shoot","Editing, captions & graphics","Trending / custom audio","Formats for every platform"],["Instagram Reels","YouTube Shorts","Facebook","LinkedIn"]),
 "ugc": ("Real people, real reactions. Creator-style content that feels like a friend's recommendation, which is why people trust and buy.",["Creator sourcing & briefing","Testimonials & reviews","Unboxing & first impressions","Product demos","How-to & routines","Ad-ready variations"],["D2C brands","Beauty & skincare","Fitness","Apps"]),
 "story": ("Every brand has a story worth watching. We find yours and tell it in a way people remember.",["Brand & founder interviews","Behind-the-scenes films","Customer stories","Mini-series formats","Launch films","Emotional storytelling"],["New launches","Founder brands","Automotive","Finance"]),
 "strategy": ("Stop guessing what to post. Get a clear plan built around your audience, competitors and goals.",["Audience & competitor research","Content pillars","Monthly content calendar","Posting schedule","Performance reviews","Growth recommendations"],["Instagram","YouTube","LinkedIn","Facebook"]),
 "viral": ("Campaigns designed to be shared. We spot trends early and turn them into ideas built for your brand.",["Trend research","Campaign concept","Multi-reel campaign shoot","Shareable hooks & formats","Launch & seeding plan","Results report"],["Launches","Festive campaigns","Events","Brand awareness"]),
 "monthly": ("Consistency wins on social. A monthly package keeps fresh content flowing without you lifting a finger.",["5, 15 or 30 reels / month","Dedicated creative team","Monthly strategy","Scheduled deliveries","Analytics & insights","Priority support"],["Growing brands","Retail & D2C","Restaurants","Services"]),
}
svc = head("Services — Reels, UGC, Storytelling & Strategy | Cinelad","Explore Cinelad's services: social media reels, UGC content, brand storytelling, social media strategy, viral campaigns and monthly content packages.","services.html")
chips = "".join(f'<a class="chip" href="#{s[0]}">{s[2]}</a>' for s in SERVICES)
svc += f'''
<section class="page-hero grain"><div class="wrap center">
  <p class="crumbs"><a href="index.html">Home</a> / Services</p>
  <h1 class="h1 split-words">Everything your brand needs to <span class="neon">win on social.</span></h1>
  <p class="lead reveal">Six services, one accountable team. Pick one, or let us combine them into a monthly plan.</p>
  <div class="chips reveal" style="justify-content:center;margin-top:30px">{chips}</div>
</div></section>
<section class="section" style="padding-top:20px"><div class="wrap">{service_cards()}</div></section>
<section class="section--alt"><div class="wrap">'''
for n,(sid, ic, t, d, pts, tag) in enumerate(SERVICES):
    lead, inc, fit = DETAIL[sid]
    inc_l = "".join(f"<li>{x}</li>" for x in inc)
    fit_c = "".join(f'<span class="chip">{x}</span>' for x in fit)
    svc += f'''<div class="svc-row{' flip' if n%2 else ''}" id="{sid}">
  <div class="{'reveal-r' if n%2 else 'reveal-l'}">{svc_visual(sid)}</div>
  <div class="reveal">
    <span class="svc-num">0{n+1}</span>
    <h2>{t}</h2>
    <p class="lead">{lead}</p>
    <div class="svc-meta"><div><h4>What's included</h4><ul class="ticks">{inc_l}</ul></div><div><h4>Perfect for</h4><div class="chips">{fit_c}</div></div></div>
    <div class="ctas" style="margin-top:0"><a href="contact.html" class="btn btn--accent">Get started {I("arrow")}</a><a href="pricing.html" class="btn btn--outline">See pricing</a></div>
  </div>
</div>'''
svc += f'''</div></section>
<section class="section"><div class="wrap">
  <div class="head head--center"><p class="eyebrow">How we work</p><h2 class="h2 split-words">From brief to <span class="serif red">final cut.</span></h2></div>
  {timeline()}
</div></section>
{cta_band()}
{footer()}'''
write("services.html", svc)

# ================================================================== WORK
work = head("Our Work — Reels & UGC Portfolio | Cinelad","Watch reels, UGC and viral campaigns created by Cinelad for brands across India.","work.html")
work += f'''
<section class="page-hero grain"><div class="wrap center">
  <p class="crumbs"><a href="index.html">Home</a> / Work</p>
  <h1 class="h1 split-words">Work that <span class="neon">speaks</span> for itself.</h1>
  <p class="lead reveal">A selection of reels, UGC and campaigns we've created. Tap any video to watch.</p>
</div></section>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="filters reveal" role="group" aria-label="Filter work"><button class="on" data-filter="all">All work</button><button data-filter="reels">Reels</button><button data-filter="ugc">UGC</button><button data-filter="campaigns">Campaigns</button></div>
  <div class="reels" data-reels></div>
  <div class="center" style="margin-top:44px"><a href="https://instagram.com/Cinelad01" target="_blank" rel="noopener" class="btn btn--outline btn--lg">{I("instagram")} See more on Instagram @cinelad01</a></div>
</div></section>
<section class="section section--alt"><div class="wrap">
  <div class="head head--center"><p class="eyebrow">Results</p><h2 class="h2 split-words">What the work <span class="serif red">delivered.</span></h2><p class="lead reveal">Results our clients have shared with us.</p></div>
  <div class="results">{chart_panel()}{minis()}</div>
</div></section>
<section class="section">{logos()}</section>
<section class="section section--alt" style="padding-top:0"><div class="wrap" style="padding-top:110px"><div class="head head--center"><p class="eyebrow">Client words</p><h2 class="h2">Loved by <span class="serif red">brands.</span></h2></div></div>{testimonials()}</section>
{cta_band('Want work like this for <span class="serif red">your brand?</span>')}
{footer()}'''
write("work.html", work)

# ================================================================== PRICING
def finder():
    def opt(v, ic, t, s): return f'<button class="opt" data-v="{v}"><span class="ic">{I(ic)}</span><span>{t}<small>{s}</small></span></button>'
    return f'''<div class="finder reveal" id="finder">
  <div class="finder__steps"><i class="on"></i><i></i><i></i></div>
  <div class="finder__q on"><p class="eyebrow">Question 1 of 3</p><h3>What's your main goal right now?</h3><div class="opts">
    {opt(1,"sparkle","Test social video","See what works first")}{opt(2,"users","Grow followers","Build a community")}{opt(3,"rupee","Drive sales","Content that converts")}</div></div>
  <div class="finder__q"><p class="eyebrow">Question 2 of 3</p><h3>How often do you want to post?</h3><div class="opts">
    {opt(1,"calendar","A few times a month","1–2 posts a week")}{opt(2,"refresh","Every few days","3–4 posts a week")}{opt(3,"bolt","Every day","Maximum visibility")}</div></div>
  <div class="finder__q"><p class="eyebrow">Question 3 of 3</p><h3>How much support do you need?</h3><div class="opts">
    {opt(1,"camera","Just the content","We handle the rest")}{opt(2,"chart","Content + insights","Analytics included")}{opt(3,"crown","Full strategy","Plan, create, optimise")}</div></div>
  <div class="finder__result"><p class="eyebrow">Our recommendation</p><h3 class="h3" data-r-name></h3><div class="big-num" data-r-price></div><p class="lead" data-r-why style="margin:0 auto 26px"></p>
    <div class="ctas" style="justify-content:center"><a data-r-book href="contact.html" class="btn btn--accent btn--lg">Book this plan {I("arrow")}</a><button data-r-again class="btn btn--outline btn--lg">Start over</button></div></div>
</div>'''
rows = [("Reels per package","5","15","30"),("Cost per reel","₹30,000","₹26,667","₹23,333"),("Concept development","Standard","Premium","Advanced"),
        ("Professional editing","y","y + VFX","y + effects"),("Trending / custom audio","Trending","Custom","Trending"),("Platform optimisation","Basic","Multi-platform","y"),
        ("Analytics & insights","n","Detailed","Performance"),("30-day content strategy","n","n","y"),("Priority support","n","y","n"),("Full content ownership","y","y","y"),("Typical delivery","7–14 days","Scheduled","Scheduled")]
def cell(v, hot=False):
    c = ' class="hot"' if hot else ""
    if v == "y": return f'<td{c}><span class="y">✓</span></td>'
    if v == "n": return f'<td{c}><span class="n">—</span></td>'
    if v.startswith("y + "): return f'<td{c}><span class="y">✓</span> {v[4:]}</td>'
    return f"<td{c}>{v}</td>"
table = "".join(f"<tr><td>{r[0]}</td>{cell(r[1])}{cell(r[2],True)}{cell(r[3])}</tr>" for r in rows)
pr = head("Pricing — Reels & Content Packages | Cinelad","Transparent pricing for Cinelad reel packages: 5 reels ₹1,50,000, 15 reels ₹4,00,000, 30 reels ₹7,00,000. Compare plans and find the right fit.","pricing.html")
pr += f'''
<section class="page-hero grain"><div class="wrap center">
  <p class="crumbs"><a href="index.html">Home</a> / Pricing</p>
  <h1 class="h1 split-words">Simple plans. <span class="neon">Serious results.</span></h1>
  <p class="lead reveal">Choose the number of reels you need. Everything from idea to final cut is included. The more you make, the less each reel costs.</p>
</div></section>
<section class="section" style="padding-top:40px"><div class="wrap">{plans()}</div></section>
<section class="section section--alt"><div class="wrap">
  <div class="head head--center"><p class="eyebrow">Not sure which plan?</p><h2 class="h2 split-words">Find your plan in <span class="serif red">30 seconds.</span></h2><p class="lead reveal">Answer three quick questions and we'll recommend the best fit.</p></div>
  {finder()}
</div></section>
<section class="section"><div class="wrap">
  <div class="head head--center"><p class="eyebrow">Compare</p><h2 class="h2 split-words">Plans <span class="serif red">side by side.</span></h2></div>
  <div class="table-scroll reveal"><table class="compare"><thead><tr><th></th><th>Starter<small>₹1,50,000</small></th><th class="hot">Growth<small>₹4,00,000 · Most popular</small></th><th>Scale<small>₹7,00,000</small></th></tr></thead><tbody>{table}</tbody></table></div>
  <p class="center" style="color:var(--muted);margin-top:24px">Need something different? <a class="link-arrow" href="contact.html?plan=Custom%20package">Ask for a custom package {I("arrow")}</a></p>
</div></section>
<section class="section section--alt"><div class="wrap faq">
  <div class="faq__head"><p class="eyebrow">Pricing FAQ</p><h2 class="h2">Before you <span class="serif red">book.</span></h2>{help_card()}</div>
  {faq([FAQ_ALL[5],FAQ_ALL[1],FAQ_ALL[0],("Can I get a custom package?","Yes. If you need a different number of reels, a one-off campaign or a mix of services, we'll put together a custom package for your goals and budget."),FAQ_ALL[6]])}
</div></section>
{cta_band()}
{footer()}'''
write("pricing.html", pr)

# ================================================================== ABOUT
ab = head("About Cinelad — Content & Social Media Studio, New Delhi","Cinelad is a New Delhi content studio creating reels, UGC and social media content that converts, for brands like Honda, Samsung and Maruti Suzuki.","about.html")
ab += f'''
<section class="page-hero grain"><div class="wrap center">
  <p class="crumbs"><a href="index.html">Home</a> / About</p>
  <h1 class="h1 split-words">We make brands <span class="neon">impossible</span> to scroll past.</h1>
  <p class="lead reveal">Cinelad is a content and social media studio in Naraina, New Delhi. We create short-form video that people actually want to watch, and that brands can measure.</p>
</div></section>
<section class="section" style="padding-top:40px"><div class="wrap split">
  <div class="collage reveal-l">
    <button class="reel" data-video="xkUJaPKz3us" aria-label="Play reel"><img src="https://i.ytimg.com/vi/xkUJaPKz3us/hqdefault.jpg" alt="" loading="lazy"><span class="reel__play"></span></button>
    <button class="reel" data-video="MTbjsB1zDog" aria-label="Play reel"><img src="https://i.ytimg.com/vi/MTbjsB1zDog/hqdefault.jpg" alt="" loading="lazy"><span class="reel__play"></span></button>
    <button class="reel" data-video="2mKusUywrlA" aria-label="Play reel"><img src="https://i.ytimg.com/vi/2mKusUywrlA/hqdefault.jpg" alt="" loading="lazy"><span class="reel__play"></span></button>
  </div>
  <div class="reveal-r">
    <p class="eyebrow">Our story</p>
    <h2 class="h2">Content that <span class="serif red">converts.</span></h2>
    <p class="lead">People scroll past ads. They stop for stories, humour, honesty and moments that feel real. That's the content we make.</p>
    <p style="color:var(--muted)">Our team handles everything: strategy, scripting, shooting, editing and delivery. Brands get one accountable partner and a steady stream of content built for how people actually use social media today.</p>
    <p style="color:var(--muted)">From national names like Honda, Samsung and Maruti Suzuki to fast-growing D2C brands, we bring the same obsession with the first second, the hook, and the result.</p>
    <div class="ctas"><a href="work.html" class="btn btn--accent">{I("play")} See our work</a><a href="contact.html" class="btn btn--outline">Work with us</a></div>
  </div>
</div></section>
<section class="section section--tight"><div class="wrap"><div class="stat-strip reveal" data-io>
  <div><b><span data-count="8">8</span><small>+</small></b><p>National brands served</p></div>
  <div><b><span data-count="400">400</span><small>%</small></b><p>Engagement lift reported by a client</p></div>
  <div><b><span data-count="14">14</span><small>days</small></b><p>Maximum typical turnaround</p></div>
  <div><b><span data-count="100">100</span><small>%</small></b><p>Content ownership for clients</p></div>
</div></div></section>
<section class="section section--alt"><div class="wrap">
  <div class="head head--center"><p class="eyebrow">What we believe</p><h2 class="h2 split-words">Our <span class="serif red">values.</span></h2></div>
  <div class="values">
    <div class="feat reveal"><div class="ic">{I("target")}</div><h3>Results over likes</h3><p>Views are nice. Sales, leads and loyal followers are the goal.</p></div>
    <div class="feat reveal"><div class="ic">{I("heart")}</div><h3>Real over polished</h3><p>Authentic content beats glossy ads. We make videos that feel human.</p></div>
    <div class="feat reveal"><div class="ic">{I("bolt")}</div><h3>Fast and reliable</h3><p>Clear timelines, agreed upfront, and delivered as promised.</p></div>
    <div class="feat reveal"><div class="ic">{I("shield")}</div><h3>Transparent</h3><p>Published pricing, full ownership and no hidden fees.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="head head--center"><p class="eyebrow">How we work</p><h2 class="h2 split-words">A process you can <span class="serif red">trust.</span></h2></div>
  {timeline()}
</div></section>
<section class="section section--tight">{logos()}</section>
{cta_band()}
{footer()}'''
write("about.html", ab)

# ================================================================== CONTACT
def pk(v, t, s, checked=False):
    return f'<label><input type="radio" name="package" value="{v}"{" checked" if checked else ""}><span>{t}<small>{s}</small></span></label>'
ct = head("Contact Cinelad — Book a Free Strategy Call","Book a free strategy call with Cinelad. Call +91 98995 91626, WhatsApp or email info.cinelad@gmail.com. Studio in Naraina, New Delhi.","contact.html")
ct += f'''
<section class="page-hero grain"><div class="wrap center">
  <p class="crumbs"><a href="index.html">Home</a> / Contact</p>
  <h1 class="h1 split-words">Let's create something <span class="neon">scroll-stopping.</span></h1>
  <p class="lead reveal">Tell us about your brand. We reply within one working day with ideas, not a sales script.</p>
</div></section>
<section class="section" style="padding-top:30px"><div class="wrap contact-grid">
  <div class="reveal-l">
    <div class="reach">
      <a href="tel:+919899591626"><span class="ic">{I("phone")}</span><span><small>Call us</small><b>+91 98995 91626</b></span><span class="go">{I("arrow")}</span></a>
      <a href="{WA_LINK}" target="_blank" rel="noopener"><span class="ic" style="color:#25d366">{WA}</span><span><small>WhatsApp</small><b>Chat with the team</b></span><span class="go">{I("arrow")}</span></a>
      <a href="mailto:info.cinelad@gmail.com"><span class="ic">{I("mail")}</span><span><small>Email</small><b>info.cinelad@gmail.com</b></span><span class="go">{I("arrow")}</span></a>
      <div><span class="ic">{I("pin")}</span><span><small>Studio</small><b>Naraina, New Delhi, India</b></span></div>
    </div>
    <div class="panel" style="margin-top:14px"><p class="eyebrow" style="margin-bottom:14px">What happens next</p>
      <ul class="ticks"><li>We review your brief and reply within one working day</li><li>Free 20-minute strategy call to understand your goals</li><li>You receive a content plan and a clear quote</li><li>Approve it and production begins</li></ul></div>
  </div>
  <form class="form reveal-r" id="form" novalidate>
    <h3>Book your free strategy call</h3>
    <p class="form__sub">Takes less than a minute.</p>
    <div class="form__row"><label>Your name *<input name="name" required autocomplete="name" placeholder="Full name"></label><label>Brand / company<input name="brand" autocomplete="organization" placeholder="Brand name"></label></div>
    <div class="form__row"><label>Phone *<input name="phone" type="tel" required autocomplete="tel" placeholder="+91"></label><label>Email<input name="email" type="email" autocomplete="email" placeholder="you@brand.com"></label></div>
    <fieldset style="border:0;padding:0;margin:0"><legend style="font-size:13px;font-weight:600;color:var(--muted);margin-bottom:8px">Package you're interested in</legend>
      <div class="pkgs">{pk("5 Reels — ₹1,50,000","5 Reels","₹1.5L")}{pk("15 Reels — ₹4,00,000","15 Reels","₹4L")}{pk("30 Reels — ₹7,00,000","30 Reels","₹7L")}{pk("Custom package","Custom","Let's talk",True)}</div></fieldset>
    <label>What do you want to achieve?<textarea name="msg" rows="4" placeholder="e.g. launch a new product, grow Instagram, more leads…"></textarea></label>
    <p class="form__err" id="formErr" role="alert"></p>
    <div class="form__btns"><button type="submit" class="btn btn--accent btn--lg" data-via="whatsapp">{WA} Send on WhatsApp</button><button type="submit" class="btn btn--outline btn--lg" data-via="email">{I("mail")} Email</button></div>
    <p class="form__fine">{I("shield")} Your details go only to Cinelad. We never share them.</p>
  </form>
</div></section>
<section class="section section--alt"><div class="wrap">
  <div class="head head--center"><p class="eyebrow">Visit us</p><h2 class="h2">Our studio in <span class="serif red">New Delhi.</span></h2></div>
  <div class="map reveal"><iframe title="Map showing Naraina, New Delhi" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Naraina,+New+Delhi,+India&output=embed"></iframe></div>
</div></section>
<section class="section"><div class="wrap faq">
  <div class="faq__head"><p class="eyebrow">FAQ</p><h2 class="h2">Quick <span class="serif red">answers.</span></h2></div>
  {faq([FAQ_ALL[6],FAQ_ALL[0],FAQ_ALL[1],FAQ_ALL[4]])}
</div></section>
{footer()}'''
write("contact.html", ct)

# ================================================================== LEGAL + 404
def simple(file, title, robots, body):
    h = head(f"{title} — Cinelad", title, file, robots)
    h += f'<section class="page-hero"><div class="wrap prose">{body}</div></section>' + footer()
    write(file, h)
simple("privacy.html","Privacy Policy","index,follow",'''<p class="eyebrow">Legal</p><h1 class="h1">Privacy <span class="serif red">Policy</span></h1>
<p>This page explains what information Cinelad collects through this website and how it is used.</p>
<h2>What we collect</h2><p>This website does not store your data. When you use the enquiry form, your details are passed to WhatsApp or your email app, and you choose whether to send them to us.</p>
<h2>How we use it</h2><p>We use the details you send only to reply to your enquiry and discuss your project. We do not sell or share your information with third parties for marketing.</p>
<h2>Third-party services</h2><p>Videos play through YouTube (privacy-enhanced mode), fonts load from Google Fonts and the map is provided by Google Maps. These services have their own privacy policies.</p>
<h2>Your choices</h2><p>To ask us to delete information you have sent, email <a href="mailto:info.cinelad@gmail.com">info.cinelad@gmail.com</a>.</p>''')
simple("terms.html","Terms of Use","index,follow",'''<p class="eyebrow">Legal</p><h1 class="h1">Terms of <span class="serif red">Use</span></h1>
<p>By using this website you agree to these terms.</p>
<h2>Website content</h2><p>All videos, images and text on this website are owned by Cinelad or its clients and may not be reused without permission.</p>
<h2>Pricing</h2><p>Package prices are shown in Indian Rupees. The final scope, price, timelines and payment terms for any project are set out in a written proposal or agreement.</p>
<h2>Content ownership</h2><p>On full payment, clients receive usage rights to the content created specifically for their brand, as described in the project agreement.</p>
<h2>Contact</h2><p>Questions? Email <a href="mailto:info.cinelad@gmail.com">info.cinelad@gmail.com</a> or call <a href="tel:+919899591626">+91 98995 91626</a>.</p>''')
simple("404.html","Page not found","noindex",f'''<p class="eyebrow"><span class="rec"></span>Error 404</p><h1 class="h1">This scene got <span class="neon">cut.</span></h1>
<p class="lead">The page you're looking for doesn't exist.</p><div class="ctas"><a class="btn btn--accent btn--lg" href="index.html">Back to home</a><a class="btn btn--outline btn--lg" href="work.html">See our work</a></div>''')

# sitemap
urls = ["","services.html","work.html","pricing.html","about.html","contact.html","privacy.html","terms.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>https://www.cinelad.com/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("built", OUT)
