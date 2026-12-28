# SEO guide cluster. Each guide: slug, fname, title, description, h1, lead, sections, faq
import json
from common import *

def G(fname, slug, title, desc, h1a, h1b, lead, sections, faq):
    return dict(fname=fname, slug=slug, title=title, desc=desc, h1a=h1a, h1b=h1b, lead=lead, sections=sections, faq=faq)

GUIDES = [
G("guide-ugc-coaching.html", "/ugc-coaching/", "UGC Coaching: What It Is, What It Costs and What to Look For",
  "What UGC coaching is, how it differs from a course, what to ask before you pay, red flags to avoid and what to expect from deal placement.",
  "UGC coaching:", " what it is and what to look for.",
  "Thinking about a UGC coach or program? Here is an honest look at what coaching should give you, how it differs from a course and how to avoid the wrong one.",
  [("What is UGC coaching?", "<p>UGC coaching is guided help to become a UGC creator: someone who makes videos for brands to use in their ads and pages. A coach shows you how to make videos brands want, how to build a portfolio, how to find and approach brands, and how to turn one-off jobs into recurring work. Good coaching is personal. It looks at your situation, your hours and your goals.</p>"),
   ("Coaching vs. a course", "<p>A self-paced course gives you information, usually at a lower price. Coaching adds feedback on your actual videos, a plan for your situation and someone to ask when you get stuck. The part that stalls most beginners is not filming, it is finding brands and landing the first deals. That is where coaching with deal placement differs from a course.</p>"),
   ("What good UGC coaching includes", "<ul class='simple-list'><li>A plan that fits your schedule, including a full-time job</li><li>Feedback on your demo videos and portfolio</li><li>Help getting in front of paying brands, not only free product</li><li>A community or live calls so you are not alone</li><li>Clear terms you can read before you pay</li></ul>"),
   ("Red flags", "<ul class='simple-list'><li>Guaranteed income or a promise of a fixed amount by a date</li><li>No clear record of real students, shown as posted</li><li>Pressure to decide on the spot</li><li>Vague answers about what is included and what it costs</li></ul><p>Be careful with anyone who promises a result. Nobody honest can. Results depend on effort, skill, niche and market conditions.</p>"),
   ("How UGC Kickstarter coaching works", f"<p>We combine 1:1 coaching, training, a private community and placement on paid brand deals, built for people who work full time. You do not need followers. See <a href='/the-program/'>what is inside the program</a>, read <a href='/how-it-works/'>how it works</a> and look at <a href='/results/'>student results as they were posted</a>. If you want to know whether it fits you, <a href='{BOOK}'>book your call</a>. We tell you honestly if it is not a fit.</p>")],
  [("How much does UGC coaching cost?", "Prices range from low-cost self-paced courses to premium coaching programs. What you pay should match the support you get. We share our investment on the call once we know whether it is a fit, and payment plans are available."),
   ("Is UGC coaching worth it?", "That depends on you. Coaching shortens the learning curve and helps with the hardest part, getting the first brand deals, but it does not replace effort and it does not guarantee income."),
   ("Do I need followers for UGC coaching?", "No. Brands pay for the videos you make, not for the size of your audience.")]),

G("guide-portfolio.html", "/ugc-portfolio-no-experience/", "UGC Portfolio With No Experience: How to Build One",
  "How to build a UGC portfolio from scratch with no experience or clients: what to film, how many videos you need and how to present your work.",
  "How to build a UGC portfolio", " with no experience.",
  "You do not need clients to build a portfolio. You need a few good demo videos and a simple way to show them.",
  [("What a UGC portfolio is", "<p>A UGC portfolio is a small collection of sample videos that shows brands what you can make for them. Brands care about three things: clear audio and light, a strong first few seconds, and a natural way of talking about a product. A portfolio proves you can do that.</p>"),
   ("How many videos do you need?", "<p>Three to five good videos are enough to start. Quality beats quantity. Show different styles, for example a talking-head review, a demo of the product in use and a short problem-and-solution video.</p>"),
   ("What to film with no clients", "<p>Use products you already own. Pick one category so you look focused: beauty, tech, apps, fitness or home are common. Film near a window, use your phone, keep the product in frame and write a simple script with a hook, a benefit and a call to action.</p>"),
   ("Where to show it", "<p>Keep it simple: a folder or page with your videos and a short line about the type of videos you make. Brands do not need a website. They need to open it fast and see your best work first.</p>"),
   ("What comes after the portfolio", f"<p>The next step is getting your work in front of brands. Many beginners stall here. In our program we help you turn demo videos into a portfolio that is ready before a brand sees it, and we place you on paid brand deals. <a href='/the-program/'>See the program</a> or <a href='{BOOK}'>book your call</a>.</p>")],
  [("Can I get UGC deals without a portfolio?", "It is much harder. Brands want to see proof you can deliver, so a few sample videos make a big difference."),
   ("Should I work for free to build a portfolio?", "Gifted product can help early on, but it should not turn into unpaid labor. The goal is paid work."),
   ("Do I need a good camera?", "No. A modern smartphone, window light and clear audio are enough to start.")]),

G("guide-brand-deals.html", "/how-to-find-ugc-brand-deals/", "How to Find UGC Brand Deals (and Get Placed on Paid Campaigns)",
  "How UGC creators find paid brand deals: marketplaces, direct outreach, agencies and deal placement. What works for beginners.",
  "How to find UGC brand deals", " as a beginner.",
  "Making videos is the easy part. Finding paying brands is where most beginners get stuck. Here are the main routes.",
  [("Route 1: UGC marketplaces and platforms", "<p>Platforms connect creators with brands that need content. They are a common starting point because the brand is already looking. Expect competition, so a focused portfolio and fast delivery matter.</p>"),
   ("Route 2: Direct outreach to brands", "<p>You contact brands yourself, usually by email or social DMs, with a short pitch and a link to your best work. It takes volume and consistency. Many beginners send too few messages, or none.</p>"),
   ("Route 3: Agencies and campaign managers", "<p>Agencies and campaign managers run content for several brands and hire creators for campaigns. Being easy to work with and delivering on time gets you invited back.</p>"),
   ("Route 4: Deal placement through a coach or program", f"<p>In our program, we place you on paid brand deals directly after a call with us. You do not have to cold pitch to land your first campaign. Brands make the final call on who they work with and placement is not guaranteed. Read <a href='/how-it-works/'>how it works</a> or <a href='{BOOK}'>book your call</a>.</p>"),
   ("Aim for recurring work", "<p>Single videos pay once. The goal is to become valuable to a brand so it keeps working with you. Depending on the brand and agreement, that can mean monthly retainers plus performance bonuses instead of random one-off videos.</p>")],
  [("How long does it take to get the first UGC deal?", "It varies. Some creators land a first paid deal within weeks, others take longer. Consistency and volume matter most. Results are individual."),
   ("Do UGC creators get paid or just free product?", "Both exist. Free product can come on top of pay, but the goal should be paid deals."),
   ("Is cold pitching necessary?", "Not always. Platforms, agencies and deal placement are alternatives, but each has its own trade-offs.")]),

G("guide-is-ugc-legit.html", "/is-ugc-legit/", "Is UGC Legit? Is It Saturated? An Honest Answer",
  "Is UGC a real way to get paid, is the market saturated and how to avoid UGC course scams. An honest look at the risks and the reality.",
  "Is UGC legit?", " An honest answer.",
  "UGC is real work that brands pay for. The doubts are fair, though, because there is also a lot of hype and plenty of get-rich-quick marketing around it.",
  [("Is UGC a real job?", "<p>Yes. Brands pay creators to make video content for their ads and pages, because it often feels more authentic than polished studio content. It is project work: you deliver videos, you invoice, and you often work as an independent contractor.</p>"),
   ("Is UGC saturated?", "<p>More people are trying UGC, so competition is real. Brands still need a steady stream of video content and keep testing new creators. What stands out is not being one more creator, it is being someone who can make videos for brands that sell, deliver on time and be easy to work with.</p>"),
   ("Where the scams and hype are", "<p>Be careful with courses that promise income, show only top results, or push you to buy fast. Check for real student results shown as posted, clear terms and honest answers. Never pay anyone who guarantees a result.</p>"),
   ("What is realistic", f"<p>Most people start part-time next to a job. Income depends on effort, skill, niche and the brands you work with, and many people earn little at first. We show student results as they were posted on our <a href='/results/'>Results page</a> and say clearly that they are individual. See our <a href='/earnings-disclaimer/'>Earnings Disclaimer</a>.</p>"),
   ("How to check a UGC coach or program", f"<ul class='simple-list'><li>Can you talk to someone before paying, without pressure?</li><li>Are the terms and what is included clear?</li><li>Do they show real students, not only one top result?</li><li>Do they say honestly when it is not a fit?</li></ul><p>You can <a href='{BOOK}'>book your call</a> with us and ask all of this.</p>")],
  [("Is UGC a scam?", "UGC itself is not. Some courses and programs oversell it, so check what you are buying and avoid guarantees."),
   ("Can UGC be a full-time income?", "For some creators yes, but results vary widely. Most start part-time."),
   ("Do I need followers?", "No. Brands pay for videos, not for your audience size.")]),

G("guide-ugc-vs-influencer.html", "/ugc-vs-influencer/", "UGC Creator vs Influencer: What Is the Difference?",
  "UGC creator vs influencer: how they differ in pay, followers, work and lifestyle, and which one fits you if you have a full-time job.",
  "UGC creator vs influencer:", " what is the difference?",
  "They both make content for brands, but the job is different. Here is the short version.",
  [("The main difference", "<p>An influencer is paid to share content with their own audience. A UGC creator makes content that the brand uses on its own channels and in its ads. So influencers sell their reach, UGC creators sell their content and skill.</p>"),
   ("Followers", "<p>Influencers need an audience. UGC creators do not. You can start with zero followers because the brand posts the video, not you.</p>"),
   ("Day to day", "<p>UGC is project work: receive a product or brief, film, edit, deliver, get paid. There is no need to post daily or build a personal brand, which is why it suits people with a 9 to 5.</p>"),
   ("Which one fits you?", f"<p>If you want to build a public audience, influencing may fit. If you want flexible, project-based income without being in front of an audience, UGC may fit. <a href='/how-to-start-ugc/'>Read how to start UGC with a full-time job</a>, or <a href='{BOOK}'>book your call</a> and we will look at your situation.</p>")],
  [("Can I be both a UGC creator and an influencer?", "Yes. Some creators do both, but the work and pay structures are different."),
   ("Which pays more?", "It depends on your skill, audience and the deals you land. Neither is guaranteed.")]),

G("guide-ugc-europe.html", "/ugc-creator-europe/", "UGC Creator in Europe: UK, Netherlands, Germany and More",
  "How to start as a UGC creator in the UK, Netherlands, Germany and the rest of Europe: working with US and European brands, taxes basics and common questions.",
  "How to become a UGC creator", " in Europe.",
  "You can make UGC from Europe. Brands in the US and Europe both hire remote creators. Here is what to think about before you start.",
  [("Can I do UGC from Europe?", "<p>Yes. UGC is delivered digitally, so you can work for brands in other countries. Some campaigns are limited to certain countries, so availability depends on the brand and campaign. We check this with you on the call, so you do not pay for something that will not work where you live.</p>"),
   ("Time zones and language", "<p>Most beginner videos are in English. Working with US brands from Europe means flexible hours, which fits well around a full-time job: you film in the evening and deliver by the deadline.</p>"),
   ("Taxes and registration", "<p>Rules differ per country, and they change. In general, once you earn money from UGC you may have to register as self-employed and declare the income. In the UK that is usually HMRC self-assessment, in the Netherlands registration with the KvK as a sole trader, and in Germany registration as a freelancer or trade, with an Impressum if you publish. This is general information, not tax advice, so check with the official authority or an accountant in your country.</p>"),
   ("Rates", "<p>Rates differ per country and per brand, and published figures vary a lot, so use them as rough guides only. Do not expect any rate to be guaranteed.</p>"),
   ("Getting started from Europe", f"<p>The steps are the same: build a small portfolio, find brands, deliver well. In our program we coach you step by step and place you on paid brand deals, with a plan that fits around your job. <a href='/how-to-start-ugc/'>Read the beginner guide</a> or <a href='{BOOK}'>book your call</a>.</p>")],
  [("Can I work with US brands from Europe?", "Often yes, depending on the campaign. Some campaigns are restricted by country."),
   ("Do I need a company to do UGC in Europe?", "It depends on your country and your income. Check with your local tax authority or an accountant."),
   ("Is there UGC work in the UK, Netherlands and Germany?", "Yes, brands in these markets use UGC. Competition and rates vary, so a focused portfolio matters.")]),
]

def _ld_faq(faq):
    return json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
def _ld_bc(title, slug):
    return json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},
        {"@type":"ListItem","position":2,"name":"UGC guides","item":SITE+"/ugc-guides/"},
        {"@type":"ListItem","position":3,"name":title,"item":SITE+slug}]})
def _ld_art(g):
    return json.dumps({"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"mainEntityOfPage":SITE+g["slug"],
        "author":{"@type":"Person","name":"Blaze Shetler"},"publisher":{"@type":"Organization","name":"UGC Kickstarter"},"dateModified":"2026-12-28","image":SITE+"/img/og-image.png"})
def render(g, all_guides):
    secs = "".join(f"<h2>{h}</h2>{b}" for h,b in g["sections"])
    faq = "".join(f'<details class="rv"><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q,a in g["faq"])
    related = "".join(f'<li><a href="{o["slug"]}">{o["title"].split(":")[0].split("(")[0].strip()}</a></li>' for o in all_guides if o["slug"]!=g["slug"])
    body = f"""
<section class="phead"><div class="wrap narrow"><div class="crumbs"><a href="/">Home</a> / <a href="/ugc-guides/">UGC guides</a> / {g['h1a'].strip(':?').strip()}</div>
<div class="eyebrow">Guide</div><h1>{g['h1a']}<span class="serif">{g['h1b']}</span></h1><p class="lead">{g['lead']}</p></div></section>
<section style="padding-top:10px"><div class="wrap narrow legal-ish">{secs}
<h2>Questions</h2><div class="faq" style="margin:0">{faq}</div>
<h2>More UGC guides</h2><ul class="simple-list">{related}<li><a href="/ugc-guides/">All UGC guides</a></li></ul>
{disc_box()}</div></section>
{cta_band()}"""
    head = ''.join(f'<script type="application/ld+json">{x}</script>' for x in (_ld_faq(g["faq"]), _ld_bc(g["title"], g["slug"]), _ld_art(g)))
    return body, head
