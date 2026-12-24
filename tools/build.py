import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import legal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def write(fname, html):
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname)

HOME_FAQ = ["Is this legit, or is it a scam?", "Do I need followers or an audience?", "I work a full-time job. Will this fit around it?",
            "Can you guarantee a result?", "What does it cost?", "What happens on the free call?"]

# ====================== HOME ======================
home = f'''
<section class="hero"><div class="wrap hero-grid">
<div>
<div class="eyebrow rv">UGC coaching and deal placement</div>
<h1 class="rv">Get paid to make videos for brands, <span class="serif">around your 9 to 5.</span> {hl("No followers needed.")}</h1>
<p class="lead rv">We help people with full-time jobs build a UGC portfolio and get placed on paid brand deals. You do not need an audience, and you do not have to cold pitch brands to land your first one.</p>
<div class="btn-row rv"><a class="btn btn-primary" href="{BOOK}">Book your free call</a><a class="btn btn-ghost" href="results.html">See student results</a></div>
<div class="assure rv"><span>Free call</span><span>No pressure</span><span>Built around a full-time job</span></div>
</div>
<div class="hero-art rv" aria-hidden="false">
<div class="shot shot-a"><img src="img/proof/rachel-5-brands-5k-retainers.webp" alt="Student message about contracts with 5 brands and $5K in monthly retainers in her first week"></div>
<div class="shot shot-b"><img src="img/proof/mmiret-higgsfield-1-6m.webp" alt="Student message about a campaign video that reached 1.6 million views"></div>
<p class="fine" style="position:absolute;left:0;bottom:-6px;max-width:300px">Individual student results. Not typical.</p>
</div>
</div></section>

<section class="stats"><div class="wrap"><div class="row rv">
<div class="stat"><b>115+</b><span>creators coached by Blaze</span></div>
<div class="stat"><b>1:1</b><span>calls with Blaze or a coach</span></div>
<div class="stat"><b>Live</b><span>group coaching calls</span></div>
<div class="stat"><b>0</b><span>followers required</span></div>
</div>
<p class="fine center" style="margin-top:14px">Student screenshots and numbers throughout this site are individual results and not typical. See the <a href="earnings-disclaimer.html">Earnings Disclaimer</a>.</p></div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">Sound familiar?</div><h2>You know you have <span class="serif">more in you</span> than this job.</h2>
<p class="lead">You just do not know what the move is. Most people we talk to are in the same spot.</p></div>
<div class="grid g2">
<div class="card pain rv"><div class="ico">1</div><div><h3>Your income stops where your boss says it does</h3><p>Even a good month is capped by someone else's pay plan, so trips and big purchases always need a second thought.</p></div></div>
<div class="card pain rv"><div class="ico">2</div><div><h3>The evenings disappear</h3><p>You get home at 7 or 8, you are done, and another day went to someone else's company. Nothing gets built.</p></div></div>
<div class="card pain rv"><div class="ico">3</div><div><h3>You tried something online and it did not stick</h3><p>A course, a side business, something. It cost you money and now you wonder if online income is real for you.</p></div></div>
<div class="card pain rv"><div class="ico">4</div><div><h3>Nobody showed you the door</h3><p>You see people your age getting paid to make content. You just do not know where to start, or if you need a following first.</p></div></div>
</div></div></section>

<section class="tint"><div class="wrap">
<div class="sec-head center"><div class="eyebrow">How we help</div><h2>We build your portfolio, then <span class="serif">place you on paid deals.</span></h2>
<p class="lead">Other programs teach you where to find deals. We hand you the deals. It is a done-with-you system in four stages.</p></div>
<div class="grid g4">
<div class="card pad step rv"><div class="num">1</div><span class="tag">Train</span><h3>Learn what brands pay for</h3><p>Step-by-step training on making ads that sell products, not content that just gets views.</p></div>
<div class="card pad step rv"><div class="num">2</div><span class="tag">Build</span><h3>Make your demo portfolio</h3><p>You record demo videos and we help you turn them into a portfolio brands take seriously.</p></div>
<div class="card pad step rv"><div class="num">3</div><span class="tag">Place</span><h3>Get put on paid deals</h3><p>After a call with Blaze or a coach, we place you on paid campaigns directly. No cold pitching for your first one.</p></div>
<div class="card pad step rv"><div class="num">4</div><span class="tag">Scale</span><h3>Stack and systemize</h3><p>Systems to cut your content hours, turn one-offs into recurring work and stack deals over time.</p></div>
</div>
<div class="btn-row center rv" style="justify-content:center"><a class="btn btn-primary" href="how-it-works.html">See how it works</a><a class="btn btn-ghost" href="program.html">What is inside</a></div>
</div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">Real people, real starting points</div><h2>Started with a job and <span class="serif">zero brand deals.</span></h2>
<p class="lead">A few messages students posted in the community. Names are shown as the students use them.</p></div>
<div class="proof">{fig("mmiret-1.6m")}{fig("rachel-10k")}{fig("malachi-5800")}{fig("samuel")}{fig("sam-e")}{fig("dj")}</div>
<div class="btn-row"><a class="btn btn-ghost" href="results.html">See all results and video stories</a></div>
{disc_box()}
</div></section>

<section class="tint"><div class="wrap">
<div class="split">
<div class="photos rv"><img class="p1" src="img/blaze/blaze-before.webp" alt="Blaze at his blue collar job, before UGC" loading="lazy"><img class="p2" src="img/blaze/blaze-now.webp" alt="Blaze today, standing next to his car" loading="lazy"></div>
<div><div class="eyebrow">Your coach</div><h2>Blaze was in a <span class="serif">9 to 5</span> too.</h2>
<p style="margin-top:18px">He was making $16 an hour in a blue collar job, at the shop at 5 AM and home around 8 PM. He did not have an audience, a personal brand or any marketing experience. He started making ads after work, kept his job while he built the skill, and later went all in.</p>
<p>Today he works from anywhere, has coached 115+ creators, and built the systems that shorten the learning curve for the people who join him.<sup>*</sup></p>
<div class="btn-row"><a class="btn btn-primary" href="blaze.html">Read Blaze's story</a></div>
<p class="fine" style="margin-top:14px">* Blaze's results are his own. They are not typical and not a promise of what you will earn.</p></div>
</div></div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">What students say</div><h2>In their <span class="serif">own words.</span></h2></div>
<div class="quotes">{"".join(review_card(r) for r in REVIEWS[:4])}</div>
<p class="fine" style="margin-top:14px">Reviews were left by students on Whop. They are individual experiences and are not typical.</p>
</div></section>

<section class="tint"><div class="wrap">
<div class="sec-head center"><div class="eyebrow">Questions</div><h2>Honest answers to the <span class="serif">big ones.</span></h2></div>
<div class="faq">{faq_html(FAQ, HOME_FAQ)}</div>
<div class="btn-row" style="justify-content:center"><a class="btn btn-ghost" href="faq.html">Read all questions</a></div>
</div></section>

{cta_band()}
'''
write("index.html", page("index.html", "UGC Kickstarter | Get placed on paid UGC brand deals around your 9 to 5",
     "UGC coaching and deal placement by Blaze Shetler for people with full-time jobs. Build a portfolio and get placed on paid brand deals. No followers needed.",
     home, extra_head=faq_jsonld(FAQ, HOME_FAQ)))

# ====================== PROGRAM ======================
program = f'''
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / The program</div>
<div class="eyebrow">The program</div><h1>Everything you need to go from <span class="serif">zero deals</span> to paid campaigns.</h1>
<p class="lead">UGC Kickstarter is coaching, training, community and deal placement in one program, built for people who work full time.</p>
<div class="btn-row"><a class="btn btn-primary" href="{BOOK}">Book your free call</a></div></div></section>

<section style="padding-top:30px"><div class="wrap">
<div class="sec-head"><h2>What is <span class="serif">inside.</span></h2></div>
<div class="grid g3">
<div class="card pad rv"><span class="tag">Training</span><h3>Blueprint to Brand Deals</h3><p>The core course. How brands think about UGC, how to make ads that sell, and how to turn one-off jobs into recurring work.</p></div>
<div class="card pad rv"><span class="tag">Portfolio</span><h3>Demo videos and portfolio help</h3><p>You build a portfolio from scratch with demo videos, and we review your work so it is ready before a brand sees it.</p></div>
<div class="card pad rv"><span class="tag">Placement</span><h3>Direct deal placement</h3><p>After your call with Blaze or a coach, we place you on paid brand campaigns ourselves. Brands make the final call on who they work with.</p></div>
<div class="card pad rv"><span class="tag">Coaching</span><h3>1:1 calls with Blaze or a coach</h3><p>Personal feedback on your work and your plan. The level of 1:1 support depends on the option you choose, and we explain it on the call.</p></div>
<div class="card pad rv"><span class="tag">Live calls</span><h3>Group coaching calls</h3><p>Live calls where you can ask questions, get your videos reviewed and learn from what other students are seeing.</p></div>
<div class="card pad rv"><span class="tag">Community</span><h3>A private community</h3><p>A place with other creators who are doing the same thing, sharing wins, campaigns and what is working right now.</p></div>
</div>
<div class="card pad rv" style="margin-top:22px"><span class="tag">Scale</span><h3>Systems for after your first deals</h3><p>Once you are placed, the focus shifts to doing it faster and stacking more. We cover systems to cut content hours, handle brand communication and build recurring relationships, not just one-off jobs.</p></div>
</div></section>

<section class="tint"><div class="wrap">
<div class="sec-head"><div class="eyebrow">The model</div><h2>Recurring brand relationships, <span class="serif">not random one-offs.</span></h2></div>
<div class="split" style="align-items:start">
<div><p>The goal is not to chase single $300 videos. It is to become valuable to brands by making ads that sell, so they keep working with you. Depending on the brand and agreement, that can mean monthly retainers plus performance bonuses for videos that perform.</p>
<p>Free product can happen alongside pay, but it is not the goal. You are not trying to become famous. You are learning how to make content that sells.</p></div>
<div class="card pad rv"><h3>Why placement matters</h3><p>Most programs show you how to find and pitch brands yourself. That is where a lot of beginners stall. Here, we build your portfolio and then put you on deals directly, so you start with real campaigns instead of cold outreach.</p></div>
</div></div></section>

<section><div class="wrap"><div class="grid g2">
<div class="card pad rv"><h3>This is a good fit if you...</h3><ul class="check" style="margin-top:12px">
<li>Have a full-time job and limited free hours</li><li>Want income that does not depend on a boss's pay plan</li><li>Are willing to follow a plan and take feedback</li><li>Can record videos and send outreach consistently</li><li>Want to work with real brands, not just collect free product</li></ul></div>
<div class="card pad rv"><h3>It is probably not for you if you...</h3><ul class="check no" style="margin-top:12px">
<li>Want a guaranteed income or a get-rich-quick plan</li><li>Do not want to make videos</li><li>Cannot spare a few focused hours each week</li><li>Would have to put yourself into financial hardship to join</li><li>Are not willing to do simple tasks when asked</li></ul></div>
</div>
<div class="center" style="margin-top:34px"><p class="lead">Not sure which side you are on? That is exactly what the free call is for.</p></div>
{disc_box()}
</div></section>

{cta_band()}
'''
write("program.html", page("program.html", "The Program | UGC Kickstarter",
     "What is inside UGC Kickstarter: training, demo portfolio, direct deal placement, coaching calls and a private community for people with full-time jobs.", program))

# ====================== BLAZE ======================
blaze = f'''
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / Meet Blaze</div>
<div class="eyebrow">Founder</div><h1>I started in a <span class="serif">blue collar job.</span> You do not need everything figured out.</h1>
<p class="lead">I am Blaze Shetler. I learned UGC while working a 9 to 5, and now I help other people do the same.</p></div></section>

<section style="padding-top:30px"><div class="wrap"><div class="split">
<div class="photos rv"><img class="p1" src="img/blaze/blaze-before.webp" alt="Blaze at his blue collar job, before UGC"><img class="p2" src="img/blaze/blaze-now.webp" alt="Blaze today, standing next to his car"></div>
<div>
<h2>Paid by the hour, <span class="serif">with a ceiling.</span></h2>
<p style="margin-top:18px">Before UGC, I worked a blue collar job at $16 an hour, later $18 before taxes. 40 to 60 hours a week. Some days I was at the shop at 5 AM and home around 8 PM. I did not hate hard work. I hated that my time had a ceiling.</p>
<p>I had no big following. I was not an influencer. I discovered how creators make ads for brands, and after long shifts I spent another 1 to 2 hours recording videos and making ads. I did not quit first. I built the skill while I was still employed.</p>
</div></div></div></section>

<section class="tint"><div class="wrap">
<div class="sec-head"><div class="eyebrow">The path</div><h2>How it went, <span class="serif">in order.</span></h2></div>
<div class="timeline">
<div class="tl rv"><b>Learned the skill after work</b><p>I invested in a mentor to shorten the learning curve: what mattered, how to approach brands, how to make better ads and how to avoid wasted months. It was not a magic shortcut. I still did the work.</p></div>
<div class="tl rv"><b>First month: about $4,800</b><p>A few free products and a few paid deals. That first month was more than I made at my 9 to 5. The months after that were around $5K to $7K, comfortable but not all in.</p></div>
<div class="tl rv"><b>Went all in</b><p>I decided to treat UGC as a real business. Results changed a lot when my commitment changed, and I reached $10K+ months, and later $15K+ months. Not everyone who does UGC gets these numbers.</p></div>
<div class="tl rv"><b>Left the job</b><p>The real win was not just the money. It was owning my time.</p></div>
<div class="tl rv"><b>Travel and freedom</b><p>I traveled the U.S. with my siblings, sold my truck, moved my things to my parents' house and left the country. I spent three months in Bali, where my first $10K UGC month happened, and I was surrounded by ambitious people who made me think bigger.</p></div>
<div class="tl rv"><b>Coaching</b><p>People kept asking how I was doing it. That turned into coaching. I have now coached 115+ creators and built a community and systems around it.</p></div>
</div>
<p class="fine">The results above are Blaze's own. {EARNINGS_DISCLAIMER}</p>
</div></section>

<section><div class="wrap">
<div class="split" style="align-items:start">
<div><div class="eyebrow">What I teach</div><h2>Make ads that sell. <span class="serif">Keep the brands.</span></h2>
<p style="margin-top:18px">UGC is not about being famous, and it is not just free products. You become valuable to brands by creating ads that sell their product, from tech and AI brands to apps and consumer products you already love.</p>
<p>The goal is recurring relationships. Depending on the brand and agreement, that can be monthly retainers plus performance bonuses, instead of random one-off videos. I built systems for finding brands, approaching them, creating better UGC and turning one-offs into recurring work. You get the roadmap, the systems and the connections. You still do the execution.</p></div>
<div class="card pad rv"><h3>The biggest lesson</h3><p>You do not need everything figured out before you start. I started with no audience, no marketing experience and no personal brand. I learned a skill, made ads, got paid, reinvested, improved, went all in and built from there.</p><p style="margin-top:14px"><b style="color:var(--ink)">Your current job does not have to be your final destination.</b></p></div>
</div></div></section>

<section class="tint"><div class="wrap">
<div class="split">
<div class="rv"><img src="img/proof/malachi-joins-as-coach.webp" alt="Blaze announcing that Malachi Moak joined as another coach for the community" style="border-radius:18px;border:1px solid var(--line);box-shadow:var(--shadow)" loading="lazy"></div>
<div><div class="eyebrow">Student turned coach</div><h2>Malachi started as a <span class="serif">student.</span></h2>
<p style="margin-top:16px">Malachi Moak joined the program as a student and is now one of the coaches in the community. You can hear his story in his own words on the <a href="results.html">Results page</a>.</p></div>
</div></div></section>

<section><div class="wrap">
<div class="sec-head"><div class="eyebrow">Hear it from me</div><h2>Watch and <span class="serif">decide for yourself.</span></h2></div>
<div class="grid g2">
{video("DBMF3HsDUlw", "Blaze's story", "Blaze's story.", "How I got from a 9 to 5 to creating ads for brands.")}
{video("1Ux8_VLV8ak", "Live UGC coaching call", "Live coaching call.", "How to land a deal with no experience.")}
</div>
<div class="btn-row"><a class="btn btn-ghost" href="{YT}" target="_blank" rel="noopener">Subscribe on YouTube</a><a class="btn btn-ghost" href="{IG}" target="_blank" rel="noopener">Follow on Instagram</a></div>
</div></section>

{cta_band()}
'''
write("blaze.html", page("blaze.html", "Meet Blaze Shetler | UGC Kickstarter",
     "Blaze Shetler went from a $16 an hour blue collar job to UGC brand deals, and has coached 115+ creators. Read his story.", blaze))

# ====================== RESULTS ======================
results = f'''
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / Results</div>
<div class="eyebrow">Results</div><h1>Real students. <span class="serif">Real screenshots.</span></h1>
<p class="lead">Everything on this page was posted by students in our community or left as a review. We are showing it as it was posted. These are individual results and not typical.</p>
{disc_box()}</div></section>

<section style="padding-top:30px"><div class="wrap">
<div class="sec-head"><div class="eyebrow">Video stories</div><h2>Hear it from <span class="serif">the students.</span></h2></div>
<div class="grid g2">
{video("zD27xEkag-E", "Malachi's story", "Malachi.", "Started with a few dollars a month from content and is now a coach in the community.")}
{video("owUOu4vg7zc", "Malik's story", "Malik.", "Warehouse job, no sales background, worked the plan and stayed coachable.")}
{video("CuGIJ_IUIYU", "Full student session", "Student session.", "A full session with students from the community.")}
{video("1Ux8_VLV8ak", "Live UGC coaching call", "Live coaching call.", "How to land a deal with no experience.")}
</div></div></section>

<section class="tint"><div class="wrap">
<div class="sec-head"><div class="eyebrow">Student wins</div><h2>Posted in the community, <span class="serif">unedited.</span></h2>
<p class="lead">Some screenshots show a single deal, some show a full month. Read the caption on each one and remember every situation is different.</p></div>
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
<p class="fine" style="margin-top:14px">Reviews were left by students on Whop and are shown as written. They are individual experiences and are not typical.</p>
</div></section>

{cta_band()}
'''
write("results.html", page("results.html", "Results and Student Stories | UGC Kickstarter",
     "Real screenshots, reviews and video stories from UGC Kickstarter students. Results are individual and not typical.", results))

# ====================== HOW IT WORKS ======================
how = f'''
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / How it works</div>
<div class="eyebrow">How it works</div><h1>From first call to <span class="serif">first paid deal.</span></h1>
<p class="lead">A simple path, built around the hours you actually have. Here is what happens from the moment you book.</p></div></section>

<section style="padding-top:30px"><div class="wrap">
<div class="timeline">
<div class="tl rv"><b>Step 1. Book a free call</b><p>Fill in a short form and pick a time. We talk about your job, your goals, how much time you have and whether UGC makes sense for you. If it is not a fit, we say so.</p></div>
<div class="tl rv"><b>Step 2. Train</b><p>You work through the training at your own pace, around your schedule. It covers how brands think, how to make ads that sell and how to approach the work like a business.</p></div>
<div class="tl rv"><b>Step 3. Build</b><p>You record demo videos and put together your portfolio. We review your work and help you improve it, so it is ready for brands.</p></div>
<div class="tl rv"><b>Step 4. Place</b><p>After a call with Blaze or one of our coaches, we place you on paid brand deals directly. No cold pitching to land your first campaign.</p></div>
<div class="tl rv"><b>Step 5. Scale</b><p>You learn systems to cut the hours it takes you to create content, turn one-off jobs into recurring work and stack deals over time.</p></div>
</div>
<p class="fine" style="margin-top:10px">Placement is not guaranteed. Brands decide who they work with, and your results depend on your effort and circumstances. See the <a href="earnings-disclaimer.html">Earnings Disclaimer</a>.</p>
</div></section>

<section class="tint"><div class="wrap">
<div class="sec-head center"><div class="eyebrow">Your week</div><h2>Built around a <span class="serif">full-time job.</span></h2>
<p class="lead">Blaze built the skill working 40 to 60 hours a week, spending 1 to 2 hours after shifts making videos. You will not need to rebuild your life. You need a few focused blocks of time and a plan.</p></div>
<div class="grid g3">
<div class="card pad rv"><h3>Short, focused sessions</h3><p>Training and content are split into steps you can finish after work or on a weekend.</p></div>
<div class="card pad rv"><h3>Feedback, not guessing</h3><p>You get coaching and reviews, so you are not stuck wondering if your videos are good enough.</p></div>
<div class="card pad rv"><h3>A community to keep you going</h3><p>Other people with jobs are doing the same thing, and you see what is working in real time.</p></div>
</div></div></section>

<section><div class="wrap"><div class="grid g2">
<div class="card pad rv"><h3>What we ask from you</h3><ul class="check" style="margin-top:12px"><li>Show up to your calls and do the tasks</li><li>Record videos and send outreach consistently</li><li>Take feedback and improve</li><li>Be honest with us about where you are stuck</li></ul></div>
<div class="card pad rv"><h3>What you get from us</h3><ul class="check" style="margin-top:12px"><li>A clear roadmap from zero to your first deals</li><li>Training, portfolio help and coaching</li><li>Direct placement on paid brand campaigns</li><li>A community and live group calls</li></ul></div>
</div></div></section>

{cta_band()}
'''
write("how-it-works.html", page("how-it-works.html", "How It Works | UGC Kickstarter",
     "Book a call, train, build your portfolio, get placed on paid brand deals and scale. How UGC Kickstarter works around a full-time job.", how))

# ====================== FAQ ======================
faq = f'''
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / FAQ</div>
<div class="eyebrow">FAQ</div><h1>Honest answers to <span class="serif">your questions.</span></h1>
<p class="lead">If you do not see your question here, ask it on the free call or send us a message.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="faq">{faq_html(FAQ)}</div>{disc_box()}</div></section>
{cta_band()}
'''
write("faq.html", page("faq.html", "FAQ | UGC Kickstarter",
     "Answers to common questions about UGC Kickstarter: followers, time, cost, results, guarantees and who the program is for.", faq, extra_head=faq_jsonld(FAQ)))

# ====================== CONTACT ======================
contact = f'''
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / Contact</div>
<div class="eyebrow">Contact</div><h1>Let's <span class="serif">talk.</span></h1>
<p class="lead">The fastest way to get an answer is to book a free call. For anything else, reach us below.</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="contact-grid">
<div class="card contact-card rv"><h3>Book a free call</h3><p>Pick a time that works for you. We talk about your situation and tell you honestly if this is a fit.</p>
<div class="btn-row"><a class="btn btn-primary" href="{BOOK}">Book your free call</a></div>
<p class="fine" style="margin-top:14px">Prefer to watch first? <a href="{VSL}">Watch the free training</a>.</p></div>
<div class="card contact-card rv"><h3>Other ways to reach us</h3>
<dl><dt>Email</dt><dd>{ph("CONTACT EMAIL")}</dd>
<dt>Company</dt><dd>{ph("COMPANY LEGAL NAME")}</dd>
<dt>Address</dt><dd>{ph("COMPANY ADDRESS")}</dd>
<dt>Follow</dt><dd><a href="{YT}" target="_blank" rel="noopener">YouTube</a> &middot; <a href="{IG}" target="_blank" rel="noopener">Instagram</a></dd></dl></div>
</div></div></section>
'''
write("contact.html", page("contact.html", "Contact | UGC Kickstarter",
     "Book a free call with UGC Kickstarter or get in touch with the team.", contact))

# ====================== LEGAL + UTILITY ======================
legal.build(write)

write("404.html", page("404.html", "Page not found | UGC Kickstarter", "Page not found.",
 f'<section class="hero"><div class="wrap center"><div class="eyebrow">404</div><h1>This page <span class="serif">does not exist.</span></h1><p class="lead">The link may be old or mistyped.</p><div class="btn-row"><a class="btn btn-primary" href="index.html">Back to home</a><a class="btn btn-ghost" href="{BOOK}">Book your free call</a></div></div></section>'))

# robots + sitemap + CNAME
pages = ["", "program.html", "blaze.html", "results.html", "how-it-works.html", "faq.html", "contact.html",
         "terms.html", "privacy.html", "cookies.html", "earnings-disclaimer.html", "meta-disclaimer.html"]
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"<url><loc>{SITE}/{p}</loc></url>\n" for p in pages) + "</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(ROOT, "CNAME"), "w") as f:
    f.write("www.ugckickstarter.com\n")
open(os.path.join(ROOT, ".nojekyll"), "w").close()
print("done")
