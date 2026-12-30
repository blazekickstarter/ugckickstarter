# Shared layout and data for the UGC Kickstarter static site.
# Run:  python3 tools/build.py   (writes the .html files into the repo root)

SITE = "https://ugckickstarter.com"
APP = "https://use.ugckickstarter.com"                # funnel app on Vercel (start, overview, book-a-call, dashboard)
BOOK = SITE + "/strategy-call/"                      # website funnel: own Maxed form (website-apply-ugc-kickstarter)
MAXED_WEB_FORM = "https://maxed.vip/blazeshetler/website-apply-ugc-kickstarter"
VSL = "https://use.ugckickstarter.com/start"         # free training video page
IG = "https://www.instagram.com/blaze_shetler/"
TT = "https://www.tiktok.com/@blaze_shetler"
YT = "https://www.youtube.com/@blaze_shetler"
LOGO = "https://use.ugckickstarter.com/start/logo.webp"   # same logo as use.ugckickstarter.com/overview
URLMAP = {"index.html":"/","program.html":"/the-program/","blaze.html":"/blaze-shetler/","results.html":"/results/","how-it-works.html":"/how-it-works/","faq.html":"/faq/","contact.html":"/contact/","terms.html":"/terms/","privacy.html":"/privacy/","cookies.html":"/cookies/","earnings-disclaimer.html":"/earnings-disclaimer/","meta-disclaimer.html":"/meta-disclaimer/","guide-start.html":"/how-to-start-ugc/","guide-earnings.html":"/how-much-do-ugc-creators-make/","guide-ugc-coaching.html":"/ugc-coaching/","guide-portfolio.html":"/ugc-portfolio-no-experience/","guide-brand-deals.html":"/how-to-find-ugc-brand-deals/","guide-is-ugc-legit.html":"/is-ugc-legit/","guide-ugc-vs-influencer.html":"/ugc-vs-influencer/","guide-ugc-europe.html":"/ugc-creator-europe/","guide-hub.html":"/ugc-guides/"}
def yt_watch(yid, t=None):
    return f"https://www.youtube.com/watch?v={yid}" + (f"&t={t}s" if t else "")

# Set to False once the yellow placeholders in the legal pages are filled in and a lawyer has reviewed them.
SHOW_DRAFT_BAR = False


SOCIAL = (f'<div class="social">'
 f'<a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg></a>'
 f'<a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 3c.3 2.4 1.7 4.2 4.2 4.4v3.1c-1.5.1-2.9-.4-4.2-1.2v6.1c0 3.2-2.4 5.6-5.5 5.6a5.5 5.5 0 0 1-5.6-5.6c0-3.3 2.8-5.8 6.2-5.5v3.2c-1.7-.4-3 .8-3 2.3 0 1.4 1.1 2.4 2.4 2.4 1.5 0 2.5-1.1 2.5-2.7V3h3z"/></svg></a>'
 f'<a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3L10 15z"/></svg></a></div>')

META_DISCLAIMER = ("This website is not endorsed by, affiliated with, or associated with Meta Platforms, Inc. "
                   "(formerly Facebook, Inc.). Facebook is a trademark of Meta Platforms, Inc.")
EARNINGS_DISCLAIMER = ("IMPORTANT: Results are not typical. We do not guarantee any specific income, sales, or financial results. "
                       "Your results depend on effort, experience, market conditions, and individual circumstances. "
                       "Past performance does not guarantee future results. Testimonials represent individual experiences and are not typical.")

def ph(t):
    return f'<span class="ph">[{t}]</span>'

OVAL = ('<svg viewBox="0 0 620 250" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" '
        'd="M148 34 C 290 4, 480 12, 556 62 C 610 100, 592 168, 466 204 C 340 238, 118 234, 54 176 C 6 130, 44 64, 200 42"/>'
        '<path class="late" pathLength="1" d="M170 16 C 230 10, 300 8, 370 12"/></svg>')

def hl(t):
    return f'<span class="hl">{t}{OVAL}</span>'

NAV = [("index.html", "Home"), ("program.html", "The program"), ("blaze.html", "Blaze Shetler"),
       ("results.html", "Results"), ("how-it-works.html", "How it works"), ("contact.html", "Contact")]

def header(cur):
    cur_attr = ' aria-current="page"'
    links = "".join(f'<a href="{URLMAP[h]}"{cur_attr if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="UGC Kickstarter home"><img class="logo-img" src="{LOGO}" alt="UGC Kickstarter" width="140" height="48"></a>
<nav class="nav" id="nav" aria-label="Main">{links}<a class="btn btn-primary btn-sm" href="{BOOK}">Book your call</a></nav>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
</div></header>'''

def footer():
    org = f'UGC Kickstarter is operated by UGC Kickstarter, LLC, 2600 Napa Valley Way, Columbia, TN.'
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-grid">
<div><a class="logo" href="/" aria-label="UGC Kickstarter home"><img class="logo-img" src="{LOGO}" alt="UGC Kickstarter" width="140" height="48"></a>
<p class="about">Coaching, training and deal placement for people with full-time jobs who want to get paid for UGC. No followers needed.</p>{SOCIAL}</div>
<div><h4>Explore</h4><ul><li><a href="/the-program/">The program</a></li><li><a href="/how-it-works/">How it works</a></li><li><a href="/results/">Results</a></li><li><a href="/blaze-shetler/">Blaze Shetler</a></li><li><a href="/contact/">Contact</a></li><li><a href="/ugc-guides/">UGC guides</a></li><li><a href="/ugc-coaching/">UGC coaching</a></li><li><a href="/how-to-start-ugc/">How to start UGC</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="{IG}" target="_blank" rel="noopener">Instagram @blaze_shetler</a></li><li><a href="mailto:blaze@ugckickstarter.com">blaze@ugckickstarter.com</a></li><li><a href="{BOOK}">Book your call</a></li></ul></div>
</div>
<div class="legalbox">
<p><b>Earnings disclaimer.</b> {EARNINGS_DISCLAIMER}</p>
<p><b>Meta disclaimer.</b> {META_DISCLAIMER}</p>
<p>{org}</p>
</div>
<div class="ftr-bottom"><span>&copy; 2026 UGC Kickstarter. All rights reserved.</span><nav class="ftr-legal" aria-label="Legal"><a href="/terms/">Terms of Service</a><a href="/privacy/">Privacy Policy</a><a href="/cookies/">Cookie Policy</a><a href="/earnings-disclaimer/">Earnings Disclaimer</a><a href="/meta-disclaimer/">Meta Disclaimer</a><button class="cookie-link" data-cookie-settings>Cookie settings</button></nav></div></div></footer>
<div class="mbar"><a class="btn btn-primary" href="{BOOK}">Book your call &rarr;</a></div>
<script src="/assets/site.js" defer></script>'''

import json as _j
SITE_LD = '<script type="application/ld+json">' + _j.dumps({"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":SITE+"/#org","name":"UGC Kickstarter","url":SITE+"/","logo":SITE+"/icon-512.png","sameAs":[IG,TT,YT]},
 {"@type":"WebSite","@id":SITE+"/#site","url":SITE+"/","name":"UGC Kickstarter","alternateName":"UGC Kickstarter","publisher":{"@id":SITE+"/#org"}},
 {"@type":"Person","name":"Blaze Shetler","url":SITE+"/blaze-shetler/","sameAs":[IG,TT,YT],"worksFor":{"@id":SITE+"/#org"}}]}) + '</script>'

def page(fname, title, desc, body, cur=None, extra_head=""):
    url = SITE + URLMAP.get(fname, "/" + fname)
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="UGC Kickstarter">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og-ugc-kickstarter.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{SITE}/img/og-ugc-kickstarter.png">
<meta name="theme-color" content="#fbfaf7">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png?v=2">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png?v=2">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="preload" href="/assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v=12">
{extra_head}{SITE_LD if fname == 'index.html' else ''}</head>
<body>
<a href="#main" class="sr" style="position:absolute;left:-9999px">Skip to content</a>
{header(cur or fname)}
<main id="main">
{body}
</main>
{footer()}
</body></html>'''

def cta_band(title=None, text=None):
    title = title or 'Curious if this <span class="serif">fits you?</span>'
    text = text or "Book your call and we will look at your situation together. We will see you there!"
    return f'''<section><div class="wrap"><div class="cta rv"><div class="eyebrow" style="color:var(--or-l)">Your next step</div><h2>{title}</h2><p>{text}</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="{BOOK}">Book your call &rarr;</a></div>
<div class="assure"><span>Free call, no strings attached</span><span>Honest advice, even if it is not a fit</span><span>A concrete plan for you</span></div></div></div></section>'''

def disc_box(extra=""):
    return f'<div class="disc rv"><b>Results are individual.</b> {EARNINGS_DISCLAIMER} {extra}</div>'

def video(yid, title, cap, sub):
    return f'''<div class="rv"><div class="vid" data-yt="{yid}" data-title="{title}"><button type="button" aria-label="Play video: {title}"><img src="https://i.ytimg.com/vi/{yid}/hqdefault.jpg" alt="" loading="lazy"><span class="play"></span></button></div>
<p class="vcap"><b>{cap}</b> {sub} <a href="{yt_watch(yid)}" target="_blank" rel="noopener">Watch on YouTube</a></p></div>'''

# ---------- proof screenshots ----------
# key: (file, name, caption, tall)
PROOF = {
 "mmiret-1.6m": ("mmiret-higgsfield-1-6m", "mmiret", "One campaign video hit 1.6M views. $4,550 from that single video.", False),
 "mmiret-10k": ("mmiret-first-10k-month", "mmiret", "Shared his first $10K month, with the month only half over.", False),
 "rachel-10k": ("rachel-first-10k-month", "Rachel Bammel", "Officially hit her first $10K month after doing UGC for 2 months.", False),
 "rachel-5": ("rachel-5-brands-5k-retainers", "Rachel Bammel", "One week in: contracts with 5 brands and $5K in monthly retainers, plus 13 brands sending free product.", False),
 "rachel-2m": ("rachel-2m-views", "Rachel Bammel", "Hit her second 2M+ view campaign video in a single month.", False),
 "rachel-focus": ("rachel-6k-and-3k", "Rachel Bammel", "Cut back to two campaigns, focused on her content, and reached the highest payout in the brand.", False),
 "malik-8k": ("malik-8k-45-days", "Malik", "Around $8K after 45 days, almost 200 submissions sent.", False),
 "malachi-5800": ("malachi-5800-month", "Malachi Moak", "Four campaigns and $5,800 in monthly income. Made $10K in his first 3 months of UGC at 18, just after dropping out of college.", False),
 "samuel": ("samuel-2400-10-days", "Samuel E Lamph", "Made $2,400 in 10 days from a mix of one-off and campaign work.", False),
 "sam-e": ("sam-ellsworth-3-campaigns", "Sam Ellsworth", "Signed onto 3 campaigns: Motion $30, Higgsfield $55 and Invo $35 per video.", False),
 "brandon": ("brandon-3000-retainers", "Brandon", "In his first week: deals lined up for $3,000 in retainers, plus a Higgsfield campaign.", True),
 "brandon-2": ("brandon-3-campaigns", "Brandon", "Two weeks into the program and already signed onto 3 campaigns at once.", False),
 "gannon": ("gannon-agency-hire", "Gannon Dykstra", "Hired by an agency to manage 3 different campaigns.", False),
 "paul-400": ("paul-trial-400", "Paul Sinkuc", "A $0 trial turned into $400+ in five days after staying consistent.", True),
 "paul-3": ("paul-new-deals", "Paul Sinkuc", "Reset his brand deals and came back to 3 new ones, with campaign managers reaching out.", False),
 "dj": ("dj-last-blue-collar-day", "@djcdstunwanted", "Finished his last blue collar workday. Full-time UGC starts today.", False),
 "stu-4": ("student-reset-4-campaigns", "UGC Kickstarter student", "Signed 4 campaigns for a total retainer value of $4,550.", True),
 "stu-28": ("student-2-8k-retainers", "UGC Kickstarter student", "Closed another $2.8K across 3 retainers.", False),
}

def fig(key):
    f, name, cap, tall = PROOF[key]
    return (f'<figure class="rv{" tall" if tall else ""}"><div class="img"><img src="/img/proof/{f}.webp" alt="Screenshot from {name}: {cap}" loading="lazy"></div>'
            f'<figcaption><b>{name}</b><span>{cap}</span></figcaption></figure>')

REVIEWS = [
 ("Rachel Bammel", "@sweetlifewithrach", "Makes it so easy to get started! It's so easy to start making money your first month and the consistent support and opportunities are amazing. Through Blaze, I was put into a deal that helped me make over $12k my third month in UGC. I highly recommend!"),
 ("Lucas Graham", "@lucasmaxgraham", "just made $600 after 4 days of joining. the opportunities and knowledge on how to ACTUALLY make money is unbelievable. blaze and UGC Kickstarter will be the reason I cash collect 5k this month"),
 ("Malachi Moak", "@malachimoak", "I got paid $600 just 2 days after joining, highly recommend this to anyone!"),
 ("Samuel E Lamph", "@samlamph", "Made my money back first month crazy information and great resources"),
 ("Talon Sisk", "@sisktalon", "Best investment I've ever made"),
]

def review_card(r):
    n, h, t = r
    ini = "".join(w[0] for w in n.split()[:2]).upper()
    return (f'<div class="card quote rv"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><p>&ldquo;{t}&rdquo;</p>'
            f'<div class="who"><div class="avatar">{ini}</div><div><b>{n}</b><span>{h} &middot; review on Whop</span></div></div></div>')

# ---------- FAQ ----------
FAQ = [
 ("Getting started", [
  ("Is this legit, or is it a scam?", "<p>Good question, and you should ask it. We would rather you check than trust us blindly. You can see real students, real screenshots and full video interviews on the <a href=\"/results/\">Results page</a>, and you can talk to us on a free call before you decide anything. We also tell you plainly that no result is guaranteed.</p>"),
  ("Do I need followers or an audience?", "<p>No. Brands pay UGC creators for the videos they make, not for the size of their following. You will not be building a personal brand or posting for an audience in this program.</p>"),
  ("Do I need experience, or to be confident on camera?", "<p>No experience needed. Confidence on camera comes from reps. The training walks you through it step by step, and you build your portfolio with demo videos before a brand ever sees your work.</p>"),
  ("I work a full-time job. Will this fit around it?", "<p>That is who this is built for. I started UGC while I still had my job, spending 1 to 2 hours after my shifts recording videos for brands. One student, Malachi, said in his interview that it was realistically about 10 hours a week in the month he hit $9.9K. Your hours will differ, and we map the work around your schedule, not the other way around.</p>"),
  ("Can I do this from outside the US?", "<p>It depends on the country and on the campaigns available. We check this with you on the call, so you do not pay for something that will not work where you live.</p>"),
 ]),
 ("Results and money", [
  ("How fast can I start earning?", "<p>It varies, and we will not give you a date. Some students land their first paid deal in the first weeks, others take longer. What moves the needle is doing the work consistently and sending enough volume. Results are individual and not typical.</p>"),
  ("Can you guarantee a result?", "<p>No, and be careful with anyone who does. A gym membership cannot guarantee you a six-pack if you do not show up. We give you the training, the portfolio support and direct deal placement. You still have to do the work.</p>"),
  ("What does it cost?", "<p>The investment depends on the level of support you need. We share it on the call, once we know whether it is a fit. Payment plans are available.</p>"),
  ("Will I make my money back?", "<p>We cannot promise that, and nobody honest can. Some students have said they made their investment back in the first month, you can read their words on the <a href=\"/results/\">Results page</a>. Others take longer. Your result depends on your effort, your consistency and your circumstances.</p>"),
  ("Can I pay after I earn, or give you a percentage?", "<p>No. The program is a flat investment. It is not paid after you earn and we do not take a percentage of your deals.</p>"),
  ("What if it does not work for me?", "<p>If you hit a wall, you are not on your own. You have coaching calls and a community to figure out what is blocking you. Terms about cancellations and refunds are in our <a href=\"/terms/\">Terms of Service</a>, and we walk through them on the call before you decide.</p>"),
 ]),
 ("Is UGC right for you?", [
  ("Is UGC saturated?", "<p>Brands keep needing video ads and keep testing new creators. What stands out is not being one more creator, it is being someone who can make videos for brands that sell. That is what we teach you to do.</p>"),
  ("Can't I just learn this for free?", "<p>You can learn a lot for free, and I share plenty on <a href=\"" + YT + "\" target=\"_blank\" rel=\"noopener\">YouTube</a>. What free videos cannot do is place you on a paid deal, review your work, or keep you accountable. That is what the program adds.</p>"),
  ("Who is this not for?", "<p>It is probably not for you if you want a guaranteed income, do not want to make videos, cannot commit a few focused hours each week, or could only afford it by putting yourself in financial hardship. If that is the case, we will say so on the call.</p>"),
  ("What happens on the free call?", "<p>It is a conversation about your situation, your goals and your schedule. If it looks like a fit, we explain how the program works and what support you would get. If it is not a fit, we tell you that too. There is no pressure to decide on the spot.</p>"),
 ]),
]

def faq_html(groups, only=None):
    out = ""
    for g, items in groups:
        if only is not None:
            items = [i for i in items if i[0] in only]
            if not items: continue
        if only is None:
            out += f'<div class="faq-group">{g}</div>'
        for q, a in items:
            out += f'<details class="rv"><summary>{q}</summary><div class="ans">{a}</div></details>'
    return out

def faq_jsonld(groups, only=None):
    import json
    ents = []
    for g, items in groups:
        for q, a in items:
            if only is None or q in only:
                import re
                ents.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}})
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents}) + "</script>"
