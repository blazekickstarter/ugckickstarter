import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import legal
import guides as GD

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def write(fname, html):
    # clean URLs: program.html -> /the-program/index.html ; the old *.html address becomes a redirect
    url = URLMAP.get(fname)
    if url and fname != "index.html":
        d = os.path.join(ROOT, url.strip("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)
        stub = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Redirecting...</title>'
                f'<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{url}">'
                f'<meta http-equiv="refresh" content="0;url={url}"><script>location.replace("{url}"+location.search+location.hash)</script></head>'
                f'<body><p>Moved to <a href="{url}">{SITE}{url}</a></p></body></html>')
        if not fname.startswith("guide-"):
            with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
                f.write(stub)
        print("wrote", url)
        return
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname)

HOME_FAQ = ["Do I need experience, or to be confident on camera?", "I work a full-time job. Will this fit around it?", "Do I need followers or an audience?",
            "What does it cost?", "What if it does not work for me?", "What happens on the free call?"]

# ====================== HOME ======================
MAL_T = 502   # Malachi, "I was super skeptical beforehand" (8:22)
home = f"""
<section class="hero"><div class="wrap hero-grid">
<div>
<div class="eyebrow rv">The place to start with UGC</div>
<h1 class="rv">Get paid for UGC, <span class="serif">around your 9 to 5.</span> {hl("No followers needed.")}</h1>
<p class="lead rv">Making videos for brands takes time and work. I show you step by step how to do it, and we place you on paid brand deals.</p>
<div class="btn-row rv"><a class="btn btn-primary" href="{BOOK}">Book your call &rarr;</a><a class="btn btn-ghost" href="/results/">See the results</a></div>
<div class="assure rv"><span>Free call, no strings attached</span></div>
</div>
<div class="hero-art rv" aria-hidden="false">
<div class="shot shot-a"><img src="/img/proof/rachel-5-brands-5k-retainers.webp" alt="Student message about contracts with 5 brands and $5K in monthly retainers in her first week"></div>
<div class="shot shot-b"><img src="/img/proof/mmiret-higgsfield-1-6m.webp" alt="Student message about a campaign video that reached 1.6 million views"></div>
<p class="fine" style="position:absolute;left:0;bottom:-6px;max-width:300px">Individual student results. Not typical.</p>
</div>
</div></section>

<section class="stats"><div class="wrap"><div class="row rv">
<div class="stat"><b>115+</b><span>people coached</span></div>
<div class="stat"><b>1:1</b><span>personal coaching</span></div>
<div class="stat"><b>Live</b><span>group calls</span></div>
<div class="stat"><b>0</b><span>followers required</span></div>
</div>
</div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">Does this sound familiar?</div><h2>You want more, but you keep <span class="serif">running into the same wall.</span></h2>
<p class="lead">It is not you. Nobody showed you the door, and you are missing a clear plan and someone who walks you through it.</p></div>
<div class="bubbles pain rv"><div class="bubble q"><div class="ico">&#10005;</div><p>You work 45 to 60 hours a week, and your income stops where someone else's pay plan says it does.</p></div><div class="bubble q"><div class="ico">&#10005;</div><p>You get home feeling like there is no time left, and the evenings disappear into scrolling.</p></div><div class="bubble q"><div class="ico">&#10005;</div><p>You already tried YouTube videos or even a course that did not work, so now you doubt whether making good money online is even realistic.</p></div><div class="bubble q"><div class="ico">&#10005;</div><p>Nobody ever showed you the door, while people your age are getting paid to make content.</p></div><div class="bubble q"><div class="ico">&#10005;</div><p>You think you need a following first, or a pile of free product, and you are afraid UGC will not work for you either.</p></div><div class="bubble q"><div class="ico">&#10005;</div><p>You know you have more in you, and you are scared that in five years your life looks exactly like it does now.</p></div></div>
<p class="pain-close rv">Sound like you? That is what UGC Kickstarter is for. We give you a clear plan and help you step by step, so you do not have to do it alone.</p>
<div class="btn-row"><a class="btn btn-primary" href="{BOOK}">Book your call &rarr;</a></div>
</div></section>

<section class="tint"><div class="wrap">
<div class="sec-head"><div class="eyebrow">What can you expect?</div><h2>What do you get <span class="serif">inside the program?</span></h2>
<p class="lead">Personal coaching comes first.</p></div>
<div class="grid g3 prog">
<div class="card pad rv"><div class="ico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5.5a3 3 0 0 1 0 5.5M18 14.5c1.7.8 3 2.6 3 5.5"/></svg></div><h3>1:1 coaching</h3><p>We guide you personally, step by step. You can always ask your questions.</p></div>
<div class="card pad rv"><div class="ico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/></svg></div><h3>A clear plan</h3><p>Everyone starts from a different place, so we make a plan that fits you and work through it together.</p></div>
<div class="card pad rv"><div class="ico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="7" width="18" height="12" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><circle cx="12" cy="13" r="2.4"/></svg></div><h3>Paid deal placement</h3><p>After a call with us, we place you on paid brand deals directly. No cold pitching to land your first one.</p></div>
<div class="card pad rv"><div class="ico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9.5 5 2.5-5 2.5z"/></svg></div><h3>A portfolio that brands take serious</h3><p>You record demo videos and we help you turn them into a portfolio that is ready before a brand ever sees it.</p></div>
<div class="card pad rv"><div class="ico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="8" cy="9" r="3"/><circle cx="17" cy="10" r="2.4"/><path d="M2.5 19c0-3 2.5-5.2 5.5-5.2s5.5 2.2 5.5 5.2M15 14.6c2.8-.5 6 1.2 6 4.4"/></svg></div><h3>A tight community</h3><p>Live group calls and a private community with people who lift each other up. You are never on your own.</p></div>
<div class="card pad rv"><div class="ico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 7.5 12 12l8-4.5z"/><path d="M7 10v5c0 1.7 2.2 3 5 3s5-1.300 5-3v-5"/><path d="M20 7.500V13"/></svg></div><h3>A skill that is yours</h3><p>You learn to make videos for brands that sell. Nobody can take that skill away from you.</p></div>
</div>
</div></section>

<section><div class="wrap"><div class="testi rv">
<a class="thumb" href="{yt_watch("zD27xEkag-E")}" target="_blank" rel="noopener" aria-label="Watch Malachi's story on YouTube"><img src="https://i.ytimg.com/vi/zD27xEkag-E/hqdefault.jpg" alt="Malachi Moak telling his story on Blaze Shetler's YouTube channel" loading="lazy"><span class="play"></span></a>
<div><blockquote>&ldquo;I was one of those people that was super skeptical beforehand&hellip; once I gave it a try and I actually sent it, I realized the outcome.&rdquo;</blockquote>
<p class="by"><b>Malachi Moak</b>Made $10K in his first 3 months of UGC, at 18 years old, just after dropping out of college.</p>
<div class="btn-row"><a class="btn btn-ghost" href="{yt_watch("zD27xEkag-E")}" target="_blank" rel="noopener">Watch his whole story</a></div>
<p class="fine" style="margin-top:12px">Results differ per person and are not guaranteed.</p></div>
</div></div></section>

<section class="tint"><div class="wrap">
<div class="sec-head"><div class="eyebrow">Why people trust us</div><h2>Trust is earned. <span class="serif">We get that.</span></h2></div>
<div class="bubbles">
<div class="bubble rv"><div class="ico"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/></svg></div><h3>Built around your 9 to 5</h3><p>You do not have to quit anything. We plan the work around the hours you actually have after your job.</p></div>
<div class="bubble rv"><div class="ico"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m5.600 5.600 12.800 12.800"/></svg></div><h3>No followers, no free-product trap</h3><p>You do not need an audience. We aim for paid brand deals, not only free products.</p></div>
<div class="bubble rv"><div class="ico"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 12 4 4 4-4"/><path d="M12 6l4-3 5 5-4 4"/><path d="m8 14 3-3 3 3 2-2"/></svg></div><h3>We place you on deals</h3><p>You do not have to cold pitch brands alone. After a call with us, we place you on paid brand deals directly.</p></div>
<div class="bubble rv"><div class="ico"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H10l-5 4v-4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z" transform="translate(0 -1)"/><path d="M8 9h8M8 12.500h5"/></svg></div><h3>Real students, shown as posted</h3><p>The screenshots and stories on this site come from students, unedited. Not every result is typical, and we say so.</p></div>
<div class="bubble rv"><div class="ico"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v6c0 4.500 3.400 7.700 8 9 4.600-1.300 8-4.500 8-9V6z"/><path d="m8.500 12 2.500 2.500 4.500-5"/></svg></div><h3>Honest on the call</h3><p>If it does not fit you, we tell you. We will never take you on if it's not the right fit on both ends.</p></div>
<div class="bubble rv"><div class="ico"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="8" cy="9" r="3"/><circle cx="17" cy="10" r="2.400"/><path d="M2.500 19c0-3 2.500-5.200 5.500-5.200s5.500 2.200 5.500 5.200M15 14.600c2.800-.5 6 1.200 6 4.400"/></svg></div><h3>You do not do it alone</h3><p>1:1 coaching, live group calls and a private community, so you always have someone to ask.</p></div>
</div>
</div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">Reviews</div><h2>People like you, <span class="serif">who just started.</span></h2>
<p class="lead">All of them stood exactly where you are now. This is what they wrote.</p></div>
<div class="quotes">{"".join(review_card(r) for r in REVIEWS[:4])}</div>
<p class="fine" style="margin-top:14px">Reviews were left by students on Whop. Results differ per person and are not guaranteed.</p>
<div class="btn-row"><a class="btn btn-ghost" href="/results/">See all results</a></div>
<div class="proof" style="margin-top:34px">{fig("mmiret-1.6m")}{fig("rachel-10k")}{fig("malachi-5800")}</div>
{disc_box()}
</div></section>

<section class="tint" id="faq"><div class="wrap">
<div class="sec-head center"><div class="eyebrow">Questions</div><h2>Got questions? <span class="serif">No problem!</span></h2></div>
<div class="faq">{faq_html(FAQ)}</div>
</div></section>

<section><div class="wrap"><div class="sec-head"><div class="eyebrow">Free guides</div><h2>New to UGC? <span class="serif">Start here.</span></h2></div>
<div class="bubbles"><a class="bubble rv" href="/how-to-start-ugc/" style="text-decoration:none"><h3>How to start UGC with a full-time job</h3><p>No followers needed. A simple 4-step plan.</p></a>
<a class="bubble rv" href="/ugc-coaching/" style="text-decoration:none"><h3>UGC coaching: what to look for</h3><p>Coaching vs a course, and the red flags.</p></a>
<a class="bubble rv" href="/how-to-find-ugc-brand-deals/" style="text-decoration:none"><h3>How to find UGC brand deals</h3><p>The four routes to paid campaigns.</p></a></div>
<div class="btn-row"><a class="btn btn-ghost" href="/ugc-guides/">All UGC guides</a></div></div></section>

{cta_band()}
"""
write("index.html", page("index.html", "UGC Kickstarter | UGC Coaching for People With a 9 to 5",
     "UGC Kickstarter helps you step by step get paid for UGC around your 9 to 5. Real 1:1 coaching, a tight community and live group calls. No followers needed. Book your call.",
     home, extra_head=faq_jsonld(FAQ)))

# ====================== PROGRAM ======================
program = f"""
<section class="phead phc"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / The program</div>
<div class="eyebrow">The program</div><h1>From <span class="serif">zero deals</span> to paid campaigns.</h1>
<p class="lead">Coaching, training, community and deal placement in one program, built for people who work full time.</p>
<div class="btn-row"><a class="btn btn-primary" href="{BOOK}">Book your call &rarr;</a></div></div></section>

<section style="padding-top:30px"><div class="wrap">
<div class="sec-head"><h2>What is <span class="serif">inside.</span></h2></div>
<div class="grid g3">
<div class="card pad rv"><h3>Training</h3><p>How brands think, how to make videos for brands that sell, and how to turn one-off jobs into recurring work.</p></div>
<div class="card pad rv"><h3>Demo videos and portfolio</h3><p>You build your portfolio from scratch, and we review your work so it is ready before a brand sees it.</p></div>
<div class="card pad rv"><h3>Paid deal placement</h3><p>After a call with us, we place you on paid brand deals directly. Brands make the final call on who they work with.</p></div>
<div class="card pad rv"><h3>1:1 coaching</h3><p>Personal feedback on your work and your plan. How much 1:1 support you get depends on your option, and we explain it on the call.</p></div>
<div class="card pad rv"><h3>Live group calls</h3><p>Ask questions, get your videos reviewed and learn from what other students are seeing.</p></div>
<div class="card pad rv"><h3>A private community</h3><p>Other creators doing the same thing, sharing wins, campaigns and what is working right now.</p></div>
</div>
<div class="card pad rv" style="margin-top:22px"><h3>After your first deals</h3><p>Once you are placed, we focus on doing it faster and stacking more: cutting content hours, handling brand communication and building recurring relationships, not just one-off jobs.</p></div>
<div class="card pad rv" style="margin-top:22px"><h3>New job opportunities, every single day</h3><p>We post paid job opportunities in the community every single day, so there is always something to apply for. Here are a few that were posted recently.</p>
<div class="jobs">
<figure><div class="img"><img src="/img/proof/job-launchpoint-45-trial.webp" alt="Community post: a couple of spots open for the Launchpoint campaign, $45 trial" loading="lazy"></div><figcaption>A Launchpoint campaign with a $45 trial.</figcaption></figure>
<figure><div class="img"><img src="/img/proof/job-pure-poker-50-base.webp" alt="Community post: creators wanted for Pure Poker, $50 base, 5 posts a day" loading="lazy"></div><figcaption>Pure Poker: $50 base, 5 posts a day.</figcaption></figure>
<figure><div class="img"><img src="/img/proof/job-gannon-trybe-creators.webp" alt="Community post from Gannon Dykstra: creators needed for campaigns on Trybe" loading="lazy"></div><figcaption>Creators needed for campaigns on Trybe.</figcaption></figure>
</div></div>
</div></section>

<section class="tint"><div class="wrap">
<div class="split" style="align-items:start">
<div><div class="eyebrow">The model</div><h2>Recurring brands, <span class="serif">not random one-offs.</span></h2>
<p style="margin-top:18px">The goal is not to chase single $300 videos. It is to become valuable to brands by making videos for brands that sell, so they keep working with you. Depending on the brand and agreement, that can mean monthly retainers plus performance bonuses.</p>
<p>Free product can come on top of pay, but it is not the goal.</p></div>
<div class="card pad rv"><h3>Why placement matters</h3><p>Most programs show you how to find and pitch brands yourself, and that is where many beginners stall. Here, we build your portfolio and then put you on deals directly.</p></div>
</div></div></section>

<section><div class="wrap"><div class="grid g2">
<div class="card pad rv"><h3>A good fit if you...</h3><ul class="check" style="margin-top:12px">
<li>Have a full-time job and limited free hours</li><li>Want income that does not depend on a boss</li><li>Will follow a plan and take feedback</li><li>Can record videos and send outreach consistently</li></ul></div>
<div class="card pad rv"><h3>Probably not for you if you...</h3><ul class="check no" style="margin-top:12px">
<li>Want a guaranteed income or a get-rich-quick plan</li><li>Do not want to make videos</li><li>Cannot spare a few focused hours each week</li><li>Would put yourself in financial hardship to join</li></ul></div>
</div>
<div class="center" style="margin-top:34px"><p class="lead">Not sure which side you are on? That is what the free call is for.</p></div>
{disc_box()}
</div></section>

{cta_band()}
"""
write("program.html", page("program.html", "UGC Coaching Program: Portfolio and Paid Brand Deals",
     "Inside the UGC Kickstarter program: training, a demo portfolio, 1:1 coaching, live calls, a community and placement on paid brand deals.", program))

# ====================== BLAZE ======================
blaze = f"""
<section class="phead"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Blaze Shetler</div>
<div class="eyebrow">Blaze Shetler</div><h1>Why <span class="serif">I do this.</span></h1>
<p class="lead">I was in a 9 to 5 too, and I felt stuck. I learned UGC next to my job, quit, and now I help other people do the same. I do not have a magic strategy. I just worked hard at one thing.</p></div></section>

<section style="padding-top:30px"><div class="wrap"><div class="split">
<div class="photos rv"><img class="p1" src="/img/blaze/blaze-before.webp" alt="Blaze at his blue collar job, before UGC"><img class="p2" src="/img/blaze/blaze-now.webp" alt="Blaze today, standing next to his car"></div>
<div>
<h2>My background: <span class="serif">paid by the hour.</span></h2>
<p style="margin-top:18px">Before UGC I worked a blue collar job at $16 an hour, later $18 before taxes. 40 to 60 hours a week. Some days I was at the shop at 5 AM and home around 8 PM. I did not hate hard work. I hated that my time had a ceiling.</p>
<p>I was also running an e-commerce store at the time, my own supplement brand, and it failed. I had no big following. I was not an influencer. I found out how creators make videos for brands, and after long shifts I spent another 1 to 2 hours recording videos for brands. I did not quit first. I built the skill while I still had my job.</p>
</div></div></div></section>

<section class="tint"><div class="wrap">
<div class="split" style="align-items:start">
<div><div class="eyebrow">When I was where you are</div><h2>The summer I <span class="serif">decided to leave.</span></h2>
<p style="margin-top:18px">Summer 2025. I was sleeping on the floor of a friend's living room just south of Nashville, making less than $4,000 a month, with no money to begin with. I had no time for the gym, my family or my friends, and when people invited me somewhere I could not go, because I worked all day, every day.</p>
<p>One day I snapped at a coworker. That is not who I am. The job and the hours had pushed me past my limit. That night I did not only tell myself. I told everyone that I would not be there by the end of the year.</p></div>
<div class="card pad rv"><h3>What scared me, and what I needed to hear</h3>
<p>I was afraid nothing would work and I would be stuck there for years. I had already tried my own e-commerce store, a supplement brand, and it failed. UGC was the thing that worked, and it became clear that was what would last.</p>
<p style="margin-top:14px">What I needed to hear came from Owen, a content coach I reached out to after I saw he did UGC: <b style="color:var(--ink)">the worst case is that you stay exactly where you already are. The situation cannot get worse.</b></p></div>
</div></div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">How it went</div><h2>My path, <span class="serif">in order.</span></h2></div>
<div class="timeline">
<div class="tl rv"><b>I learned the skill after work</b><p>I invested in a mentor to shorten the learning curve: what mattered, how to approach brands, how to make better videos for brands and how to avoid wasted months. It was not a magic shortcut. I still did the work.</p></div>
<div class="tl rv"><b>First month: $4,800, in 1 to 2 hours a day</b><p>My supplement brand had failed, so I only put 1 to 2 hours a day into UGC. A few free products and a few paid deals. That first month was more than I made at my 9 to 5. The months after were around $5K to $7K, comfortable but not all in.</p></div>
<div class="tl rv"><b>I went all in</b><p>I decided to treat UGC as a real business. My results changed a lot when my commitment changed. I reached $10K+ months, and later $15K+ months. Not everyone who does UGC gets these numbers.</p></div>
<div class="tl rv"><b>I quit in September 2025</b><p>The real win was not just the money. It was owning my time.</p></div>
<div class="tl rv"><b>Travel and freedom</b><p>I traveled the U.S. with my siblings, sold my truck, moved my things to my parents' house and left the country. I spent three months in Bali, where my first $10K UGC month happened, surrounded by ambitious people who made me think bigger.</p></div>
<div class="tl rv"><b>Coaching</b><p>People kept asking how I was doing it. That turned into coaching. I have now coached 115+ creators and built a community and systems around it.</p></div>
</div>
<p class="fine">These results are my own. {EARNINGS_DISCLAIMER}</p>
</div></section>

<section class="tint"><div class="wrap">
<div class="split" style="align-items:start">
<div><div class="eyebrow">What I want to give you</div><h2>Make videos that sell. <span class="serif">Keep the brands.</span></h2>
<p style="margin-top:18px">UGC is not about being famous, and it is not just free products. You become valuable to brands by making videos for brands that sell their product, from tech and AI brands to apps and consumer products you already love.</p>
<p>The goal is recurring relationships. Depending on the brand and agreement, that can be monthly retainers plus performance bonuses instead of random one-off videos. I built systems for finding brands, approaching them, making better UGC and turning one-offs into recurring work. You get the roadmap, the systems and the connections. You still do the execution.</p></div>
<div class="card pad rv"><h3>The biggest lesson</h3><p>You do not need everything figured out before you start. I started with no audience, no marketing experience and no personal brand. I learned a skill, made videos for brands, got paid, reinvested, improved, went all in and built from there.</p><p style="margin-top:14px"><b style="color:var(--ink)">Your current job does not have to be your final destination.</b></p></div>
</div></div></section>



<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">On YouTube</div><h2>Watch and <span class="serif">decide for yourself.</span></h2></div>
<div class="grid g2">
{video("DBMF3HsDUlw", "From Homeless to $20K/m in 6 months at 19", "From homeless to $20K/m.", "A story from my channel.")}
{video("-4M7vMQEeps", "What is UGC and how to start", "What is UGC.", "How UGC works and how to start.")}
</div>
<div class="btn-row"><a class="btn btn-ghost" href="{YT}" target="_blank" rel="noopener">My YouTube channel</a><a class="btn btn-ghost" href="{IG}" target="_blank" rel="noopener">Follow me on Instagram</a></div>
</div></section>

{cta_band()}
"""
write("blaze.html", page("blaze.html", "Blaze Shetler: From a $16/Hour Job to UGC Coach",
     "Blaze Shetler went from a $16 an hour blue collar job to paid UGC brand deals and has coached 115+ creators. Read his story.", blaze))

# ====================== RESULTS ======================
results = f"""
<section class="phead phc"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Results</div>
<div class="eyebrow">Results</div><h1>People like you, <span class="serif">who just started.</span></h1>
<p class="lead">Everything on this page was posted by students in our community or left as a review. We show it as it was posted. Results differ per person and are not guaranteed.</p>
{disc_box()}</div></section>

<section style="padding-top:30px"><div class="wrap">
<div class="sec-head"><div class="eyebrow">Video stories</div><h2>Hear it from <span class="serif">the students.</span></h2></div>
<div class="grid g2">
{video("zD27xEkag-E", "Malachi's story", "Malachi.", "Made $10K in his first 3 months of UGC, at 18 years old, just after dropping out of college.")}
{video("owUOu4vg7zc", "Malik's story", "Malik.", "From a warehouse job to around $8K a month with UGC.")}
</div>
<div class="btn-row"><a class="btn btn-ghost" href="{YT}" target="_blank" rel="noopener">More on my YouTube channel</a></div>
</div></section>

<section class="tint"><div class="wrap">
<div class="sec-head"><div class="eyebrow">Student wins</div><h2>Posted in the community, <span class="serif">unedited.</span></h2>
<p class="lead">Some screenshots show a single deal, some a full month. Read the caption on each one, and remember every situation is different.</p></div>
<div class="proof">
{fig("rachel-10k")}{fig("rachel-5")}{fig("rachel-2m")}
{fig("mmiret-1.6m")}{fig("mmiret-10k")}{fig("malachi-5800")}
{fig("malik-8k")}{fig("samuel")}{fig("sam-e")}
{fig("brandon")}{fig("brandon-2")}{fig("gannon")}
{fig("dj")}{fig("stu-4")}{fig("stu-28")}
{fig("rachel-focus")}{fig("paul-400")}{fig("paul-3")}
</div>
{disc_box("Some students on this page started with prior sales, business or content experience and some did not. Your starting point, effort and circumstances will be different.")}
</div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">Reviews</div><h2>What students wrote <span class="serif">on Whop.</span></h2></div>
<div class="quotes">{"".join(review_card(r) for r in REVIEWS)}</div>
<p class="fine" style="margin-top:14px">Reviews were left by students on Whop and are shown as written. Results differ per person and are not guaranteed.</p>
</div></section>

{cta_band()}
"""
write("results.html", page("results.html", "UGC Results and Student Stories | UGC Kickstarter",
     "Real screenshots, reviews and video stories from UGC creators who started with a 9 to 5. Results are individual and not guaranteed.", results))

# ====================== HOW IT WORKS ======================
how = f"""
<section class="phead phc"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / How it works</div>
<div class="eyebrow">This is how it works</div><h1>From your first call to <span class="serif">your first paid deal.</span></h1>
<p class="lead">A simple path, built around the hours you actually have.</p></div></section>

<section style="padding-top:30px"><div class="wrap">
<div class="timeline">
<div class="tl rv"><b>Step 1. Book your call</b><p>You start with a call. We get to know each other, look at where you are now and where you want to go.</p></div>
<div class="tl rv"><b>Step 2. We make a plan together</b><p>Together we decide which steps fit you best, around your job and your schedule.</p></div>
<div class="tl rv"><b>Step 3. Train and build</b><p>You work through the training at your own pace and record demo videos for your portfolio. We review your work and help you improve it.</p></div>
<div class="tl rv"><b>Step 4. We place you on paid brand deals</b><p>After a call with us, we place you on paid brand deals directly. No cold pitching to land your first campaign.</p></div>
</div>
<p class="fine" style="margin-top:10px">Placement is not guaranteed. Brands decide who they work with, and your results depend on your effort and circumstances. See the <a href="/earnings-disclaimer/">Earnings Disclaimer</a>.</p>
</div></section>

<section class="tint"><div class="wrap"><div class="grid g2">
<div class="card pad rv"><h3>What we ask from you</h3><ul class="check" style="margin-top:12px"><li>Show up to your calls and do the tasks</li><li>Record videos and send outreach consistently</li><li>Take feedback and improve</li></ul></div>
<div class="card pad rv"><h3>What you get from us</h3><ul class="check" style="margin-top:12px"><li>A clear plan from zero to your first deals</li><li>Training, portfolio help and 1:1 coaching</li><li>Placement on paid brand deals, a community and live group calls</li></ul></div>
</div></div></section>

{cta_band()}
"""
write("how-it-works.html", page("how-it-works.html", "How UGC Coaching Works: From Call to First Paid Deal",
     "Book a call, make a plan, train, build your portfolio and get placed on paid brand deals, all around your full-time job.", '<div class="allc">' + how + "</div>"))

# ====================== FAQ ======================
faq = f"""
<section class="phead"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / FAQ</div>
<div class="eyebrow">FAQ</div><h1>Got questions? <span class="serif">No problem!</span></h1>
<p class="lead">Here are the questions people ask us most. Do not see yours? Ask it on the free call.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="faq">{faq_html(FAQ)}</div>{disc_box()}</div></section>
{cta_band()}
"""
write("faq.html", page("faq.html", "UGC FAQ: Followers, Time, Cost and Results",
     "Answers to common questions about starting UGC with a full-time job: followers, time, cost, results, guarantees and who it is for.", faq, extra_head=faq_jsonld(FAQ)))

# ====================== CONTACT ======================
contact = f'''
<section class="phead"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Contact</div>
<div class="eyebrow">Contact</div><h1>Let's <span class="serif">talk.</span></h1>
<p class="lead">The fastest way to get an answer is to book a free call. For anything else, reach us below.</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="contact-grid">
<div class="card contact-card rv"><h3>Book your call</h3><p>We look together at your situation and where you want to go, and see if this fits. If it is a fit on both ends, we talk next steps. No strings attached.</p>
<div class="btn-row"><a class="btn btn-primary" href="{BOOK}">Book your call &rarr;</a></div></div>
<div class="card contact-card rv"><h3>Direct contact</h3><p>Do you have a question? Send me a message on <a href="{IG}" target="_blank" rel="noopener">@blaze_shetler</a> on Instagram and I will get back to you personally.</p>
<p class="follow">Follow me</p>{SOCIAL}</div>
</div></div></section>
'''
write("contact.html", page("contact.html", "Contact UGC Kickstarter | Book Your Call",
     "Book your call with UGC Kickstarter or send Blaze a message on Instagram.", contact))


# ====================== GUIDES (SEO) ======================
G1_FAQ=[("Can I do UGC with a full-time job?","Yes. UGC is project work you can record and edit in the evening or on weekends. Plan fixed time blocks and only accept what you can deliver on time."),
 ("Do I need followers to get paid for UGC?","No. Brands pay UGC creators for the videos they make, not for the size of their audience. You deliver the video, and the brand uses it."),
 ("How do I get my first UGC deal with no portfolio?","Record a few demo videos for products you already have, then send them to brands or apply through campaigns. A coach can place you on deals directly, as we do in our program.")]
g1 = f"""
<section class="phead"><div class="wrap narrow"><div class="crumbs"><a href="/">Home</a> / How to start UGC</div>
<div class="eyebrow">Guide</div><h1>How to start UGC <span class="serif">with a full-time job and no followers.</span></h1>
<p class="lead">A plain-English guide from Blaze Shetler: what UGC is, what you need, and how to fit it around a 9 to 5.</p></div></section>
<section style="padding-top:10px"><div class="wrap narrow legal-ish">
<h2>What is UGC?</h2>
<p>UGC stands for user-generated content. As a UGC creator you make short videos for brands, for example someone talking about a product, showing it in use or reacting to it. The brand then uses your video in its own ads and pages. You are not posting to your own audience, which is why you do not need followers.</p>
<h2>What you need to start</h2>
<p>A smartphone, decent light near a window, and a few products you already own. You do not need expensive gear. What matters is that your videos are clear, show the product well and hold attention in the first seconds.</p>
<h2>Step by step</h2>
<ol class="simple-ol">
<li><b>Record 3 to 5 demo videos.</b> Use products you already have. These are your portfolio before you have any clients.</li>
<li><b>Pick a simple niche.</b> Beauty, tech, apps, fitness or home are common. Pick something you can talk about naturally.</li>
<li><b>Send your work to brands or apply to campaigns.</b> Volume matters. Most beginners stall here because they send too little, or nothing at all.</li>
<li><b>Deliver on time, then ask for more.</b> Brands that like your videos often come back. Recurring work is worth more than one-off jobs.</li>
</ol>
<h2>Fitting UGC around your job</h2>
<p>I started while I still had my blue collar job. After long shifts I spent 1 to 2 hours a day recording videos for brands. Block fixed times in your week, batch your filming on one evening, and never promise more than you can finish. Keep your job until your UGC income is steady.</p>
<h2>Where coaching fits</h2>
<p>You can learn most of this alone. What takes the longest is finding brands and getting the first deals. In our program, we coach you step by step and place you on paid brand deals directly. <a href="/the-program/">See what is inside the program</a> or <a href="{BOOK}">book your call</a> and we will tell you honestly if it fits.</p>
<h2>Questions</h2>
<div class="faq" style="margin:0">{"".join(f'<details class="rv"><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q,a in G1_FAQ)}</div>
<h2>More UGC guides</h2><ul class="simple-list"><li><a href="/ugc-portfolio-no-experience/">UGC portfolio with no experience</a></li><li><a href="/how-to-find-ugc-brand-deals/">How to find UGC brand deals</a></li><li><a href="/ugc-coaching/">UGC coaching: what to look for</a></li><li><a href="/ugc-guides/">All UGC guides</a></li></ul>
{disc_box()}
</div></section>
{cta_band()}
"""
def _ld(faq):
    import json
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})+'</script>'
write("guide-start.html", page("guide-start.html","How to Start UGC With a Full-Time Job (No Followers)",
  "How to start UGC next to your 9 to 5 with no followers: what UGC is, what you need, a 4-step plan and how to fit it around your job.", g1, extra_head=_ld(G1_FAQ)))

G2_FAQ=[("How much do beginner UGC creators charge per video?","Published guides commonly quote about $75 to $400 per video for beginners, depending on niche, usage rights and who you ask. These are market estimates, not promises of income."),
 ("Do UGC creators earn monthly retainers?","Some do. Depending on the brand and agreement, deals can include monthly retainers plus performance bonuses, instead of random one-off videos. This is not guaranteed."),
 ("Can UGC replace a full-time salary?","For some creators it can, but results vary a lot with effort, skill, niche and market conditions. Most people start part-time next to a job.")]
g2 = f"""
<section class="phead"><div class="wrap narrow"><div class="crumbs"><a href="/">Home</a> / What UGC creators earn</div>
<div class="eyebrow">Guide</div><h1>How much do UGC creators <span class="serif">really make?</span></h1>
<p class="lead">A realistic look at UGC rates and income, with the caveats that matter.</p></div></section>
<section style="padding-top:10px"><div class="wrap narrow legal-ish">
<h2>Typical rates per video</h2>
<p>There is no fixed price. Published guides for beginners commonly quote somewhere between about $75 and $400 per video. Where you land depends on your niche, how good your videos are, how many revisions the brand wants and whether the brand may also use your video in paid ads (usage rights usually cost extra). Treat these numbers as market estimates, not as a promise of what you will earn.</p>
<h2>One-off videos vs. recurring work</h2>
<p>Single videos add up slowly. The bigger step is becoming valuable to a brand so it keeps working with you. Depending on the brand and agreement, that can mean a monthly retainer plus performance bonuses. This is what we focus on in our coaching, and we explain it on the call.</p>
<h2>What affects your income</h2>
<ul class="simple-list">
<li>How many brands you contact and how consistently</li>
<li>The quality of your portfolio</li>
<li>Your niche and the brands you target</li>
<li>Delivery speed and how easy you are to work with</li>
<li>The hours you can put in next to your job</li>
</ul>
<h2>Be careful with big income claims</h2>
<p>Many sales pages show screenshots of top results. Those are not typical. We show student results as they were posted and say clearly that they are individual. You can see them on our <a href="/results/">Results page</a>, and read our <a href="/earnings-disclaimer/">Earnings Disclaimer</a>.</p>
<h2>Want to know what is realistic for you?</h2>
<p>It depends on your starting point and your time. <a href="{BOOK}">Book your call</a> and we will look at your situation together, and tell you honestly if this is a fit.</p>
<h2>Questions</h2>
<div class="faq" style="margin:0">{"".join(f'<details class="rv"><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q,a in G2_FAQ)}</div>
<h2>More UGC guides</h2><ul class="simple-list"><li><a href="/is-ugc-legit/">Is UGC legit?</a></li><li><a href="/ugc-creator-europe/">UGC creator in Europe</a></li><li><a href="/ugc-coaching/">UGC coaching: what to look for</a></li><li><a href="/ugc-guides/">All UGC guides</a></li></ul>
{disc_box()}
</div></section>
{cta_band()}
"""
write("guide-earnings.html", page("guide-earnings.html","How Much Do UGC Creators Make? Rates and Realistic Income",
  "What UGC creators charge per video, what affects income, and why big earnings claims need a closer look. A realistic guide for beginners.", g2, extra_head=_ld(G2_FAQ)))


# ====================== GUIDE CLUSTER + HUB ======================
ALL = GD.GUIDES
for g in ALL:
    body, head = GD.render(g, ALL + [dict(slug="/how-to-start-ugc/", title="How to start UGC with a full-time job"), dict(slug="/how-much-do-ugc-creators-make/", title="How much do UGC creators make")])
    write(g["fname"], page(g["fname"], g["title"], g["desc"], body, extra_head=head))
cards = [("/ugc-coaching/","UGC coaching: what it is and what to look for"),("/how-to-start-ugc/","How to start UGC with a full-time job"),
 ("/how-much-do-ugc-creators-make/","How much do UGC creators make?"),("/ugc-portfolio-no-experience/","UGC portfolio with no experience"),
 ("/how-to-find-ugc-brand-deals/","How to find UGC brand deals"),("/is-ugc-legit/","Is UGC legit? Is it saturated?"),
 ("/ugc-vs-influencer/","UGC creator vs influencer"),("/ugc-creator-europe/","UGC creator in Europe: UK, NL, Germany")]
hubhtml = f"""
<section class="phead"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / UGC guides</div>
<div class="eyebrow">UGC guides</div><h1>Everything you need to know <span class="serif">about getting paid for UGC.</span></h1>
<p class="lead">Honest, practical guides for beginners with a full-time job, in the US, the UK and Europe.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="bubbles">{"".join(f'<a class="bubble rv" href="{u}" style="text-decoration:none"><h3>{t}</h3><p>Read the guide</p></a>' for u,t in cards)}</div>{disc_box()}</div></section>
{cta_band()}"""
write("guide-hub.html", page("guide-hub.html","UGC Guides: How to Start, Get Paid and Find Brand Deals | UGC Kickstarter","Free UGC guides: how to start with a full-time job, rates, portfolio, finding brand deals, coaching and working from the US, UK and Europe.", hubhtml))

# ====================== LEGAL + UTILITY ======================
legal.build(write)

write("404.html", page("404.html", "Page not found | UGC Kickstarter", "Page not found.",
 f'<script>(function(){{var p=location.pathname;if(/^\\/(start|overview|book-a-call|dashboard)(\\/|$)/.test(p)){{location.replace("{APP}"+p+location.search+location.hash)}}}})();</script>'+
 f'<section class="hero"><div class="wrap center"><div class="eyebrow">404</div><h1>This page <span class="serif">does not exist.</span></h1><p class="lead">The link may be old or mistyped.</p><div class="btn-row"><a class="btn btn-primary" href="/">Back to home</a><a class="btn btn-ghost" href="{BOOK}">Book your call</a></div></div></section>'))

# ---- old funnel links keep working: redirect to the funnel app, keeping ?utm=... and #hash ----
def redirect_page(path):
    target = f"{APP}/{path}"
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Redirecting...</title>'
            f'<meta name="robots" content="noindex"><link rel="canonical" href="{target}">'
            f'<noscript><meta http-equiv="refresh" content="0;url={target}"></noscript>'
            f'<script>location.replace("{target}"+location.search+location.hash)</script></head>'
            f'<body><p>Redirecting to <a href="{target}">{target}</a></p></body></html>')
for d in ["start", "overview", "book-a-call", "dashboard"]:
    os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    with open(os.path.join(ROOT, d, "index.html"), "w", encoding="utf-8") as f:
        f.write(redirect_page(d))
    print("wrote", d + "/index.html")


# ---- website booking page: embeds the website-only Maxed form (separate funnel from the VSL) ----
def strategy_page():
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Book your strategy call | UGC Kickstarter</title><meta name="robots" content="noindex,follow"><link rel="canonical" href="{SITE}/strategy-call/">
<link rel="icon" href="/favicon-48.png?v=2"><style>
html,body{{margin:0;height:100%;background:#F8EEE0;font-family:Outfit,Inter,system-ui,sans-serif}}
.top{{height:56px;display:flex;align-items:center;justify-content:space-between;padding:0 18px;background:#000}}
.top img{{height:34px;display:block}}.top a.back{{color:#fff;font-size:14px;text-decoration:none;opacity:.8}}
iframe{{display:block;width:100%;height:calc(100% - 56px);border:0}}
</style></head><body>
<div class="top"><a href="/"><img src="{LOGO}" alt="UGC Kickstarter"></a><a class="back" href="/">Back to site</a></div>
<iframe id="f" title="Book your call" allow="clipboard-write"></iframe>
<noscript><p style="padding:24px"><a href="{MAXED_WEB_FORM}">Open the booking form</a></p></noscript>
<script>(function(){{var q=new URLSearchParams(location.search);if(!q.get("utm_source"))q.set("utm_source","website");if(!q.get("utm_medium"))q.set("utm_medium","site");
document.getElementById("f").src="{MAXED_WEB_FORM}?"+q.toString();}})();</script>
</body></html>"""
os.makedirs(os.path.join(ROOT,"strategy-call"),exist_ok=True)
with open(os.path.join(ROOT,"strategy-call","index.html"),"w",encoding="utf-8") as f: f.write(strategy_page())
print("wrote strategy-call/index.html")

# robots + sitemap + CNAME
pages = [URLMAP[k].lstrip("/") for k in URLMAP]
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"<url><loc>{SITE}/{p}</loc><lastmod>2026-12-28</lastmod></url>\n" for p in pages) + "</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(ROOT, "CNAME"), "w") as f:
    f.write("ugckickstarter.com\n")
open(os.path.join(ROOT, ".nojekyll"), "w").close()
print("done")
