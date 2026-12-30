# Legal page drafts. Yellow [PLACEHOLDERS] must be filled in and a qualified lawyer should review everything before launch.
from common import *
import datetime as _dt

CO = "UGC Kickstarter, LLC"
ADDR = "2600 Napa Valley Way, Columbia, TN"
EMAIL = '<a href="mailto:blaze@ugckickstarter.com">blaze@ugckickstarter.com</a>'
LAW = ph("GOVERNING LAW / JURISDICTION")
_t = _dt.date.today()
UPDATED = f"{_t.strftime('%B')} {_t.day}, {_t.year}"   # refreshed on every build/publish

def wrap(title, intro, inner):
    bar = ('<div class="draftbar"><b>Draft for review.</b> Yellow items are placeholders. Fill them in and have a lawyer review this page before launch. '
           'Remove this bar by setting SHOW_DRAFT_BAR = False in tools/common.py.</div>') if SHOW_DRAFT_BAR else ""
    return f'''<section class="phead"><div class="wrap narrow"><div class="crumbs"><a href="/">Home</a> / {title}</div><h1>{title}</h1></div></section>
<section class="legal"><div class="wrap narrow"><div class="doc">{bar}<p class="meta">Last updated: {UPDATED}</p><p>{intro}</p>{inner}</div></div></section>'''

TERMS = f'''
<h2>1. Who we are</h2>
<p>This website and the UGC Kickstarter program (together, the "Services") are operated by {CO} ("UGC Kickstarter", "we", "us", "our"), {ADDR}. You can contact us at {EMAIL}.</p>
<h2>2. Accepting these terms</h2>
<p>By visiting this website, booking a call, or buying or joining any UGC Kickstarter product, you agree to these Terms of Service and to our <a href="/privacy/">Privacy Policy</a>, <a href="/cookies/">Cookie Policy</a>, <a href="/earnings-disclaimer/">Earnings Disclaimer</a> and <a href="/meta-disclaimer/">Meta Disclaimer</a>. If you do not agree, please do not use the Services.</p>
<h2>3. What we provide</h2>
<p>UGC Kickstarter provides education, coaching, mentorship, community access and introductions to brand opportunities related to user-generated content (UGC). Depending on the option you choose, this may include training videos, a course, portfolio feedback, one-on-one calls, live group calls, access to a private community, and help being placed on brand campaigns. What is included in your option is described to you before you pay.</p>
<p>The Services are educational and informational. They are not legal, tax, accounting, financial or investment advice.</p>
<h2>4. No guarantee of results</h2>
<p>We do not promise or guarantee any income, number of deals, number of views, or any other result. Results shown on this website are individual, are not typical and are not a promise of what you will achieve. Your results depend on your effort, consistency, skills, experience, the brands and market conditions, and many other factors outside our control. Please read our <a href="/earnings-disclaimer/">Earnings Disclaimer</a>.</p>
<h2>5. Deal placement</h2>
<p>When we place or introduce you to a brand or campaign, we do so as a service to help you get started. We do not guarantee that you will be placed, that any brand will work with you, or that any deal will continue, renew or pay a specific amount. Brands and campaign managers make their own decisions and set their own terms.</p>
<p>Any agreement about your work, rates and payment is between you and the brand or platform. We are not your employer, agent or representative, we are not a party to those agreements, and we are not responsible for a brand's or platform's actions or for late or missed payments.</p>
<h2>6. You are an independent business</h2>
<p>You work for yourself. Nothing in these terms creates an employment, partnership, agency or joint venture relationship between you and us. You are responsible for your own taxes, business registration, insurance, contracts, and for following the rules that apply to you where you live.</p>
<h2>7. Eligibility</h2>
<p>You must be at least 18 years old and able to enter a binding contract to buy our Services. If you are under 18, you may only take part if your parent or legal guardian agrees, and they must be present on our first calls with you. You confirm that the information you give us is accurate. We may decline or end access if we think the Services are not suitable for you or if you break these terms.</p>
<h2>8. Prices, payment plans and refunds</h2>
<p>Prices are shared with you before you pay, and are shown in the currency stated at checkout. If you choose a payment plan, you agree to pay each instalment on time. Failed or missed payments may lead to paused access until the balance is settled.</p>
<h3>Cancellations and refunds</h3>
<p>These rules apply if you are a consumer, meaning you buy the Services for personal use and not for a business.</p>
<ul>
<li><b>Right to withdraw.</b> You can cancel your purchase without giving a reason within 14 days after you bought it.</li>
<li><b>How to withdraw.</b> Email us at {EMAIL} and tell us clearly that you want to withdraw. We will confirm that we received your message as soon as we can.</li>
<li><b>Your refund.</b> If you withdraw within the 14 days, you get back 100% of what you paid. We pay it back as soon as possible and no later than 14 days after we receive your withdrawal, to the same account or payment method you used to pay, unless we agree another method with you in writing.</li>
<li><b>If you already started.</b> If you asked us to start the Services within the 14 days and you already used part of them, you pay for the part we already delivered. You get a refund for the part we have not delivered yet. We will tell you the exact amounts before we refund you.</li>
<li><b>Services that start right away.</b> Some of our Services are digital, such as training videos and other course materials. If you clearly ask us to start during the 14 days and confirm this when you pay, you agree that your right to withdraw ends once the Services have been fully delivered, which is when you have received everything you ordered.</li>
<li><b>After you withdraw.</b> You can no longer use the digital content and other materials you received, and you must return any documents or materials we gave you within 14 days.</li>
</ul>
<h2>9. Your responsibilities</h2>
<ul><li>Use the Services lawfully and honestly.</li><li>Do the work the program asks of you. The program works through your effort.</li><li>Follow brand briefs, platform rules, advertising disclosure rules and any laws that apply to the content you create, including disclosing paid partnerships where required.</li><li>Do not share your login or the program materials with others.</li></ul>
<h2>10. Intellectual property</h2>
<p>All course materials, training videos, templates, scripts, systems, branding and other content that we provide belong to us or our licensors. We give you a personal, limited, non-transferable licence to use them for your own learning and your own business while you have access. You may not copy, resell, share, publish or redistribute them without our written permission.</p>
<p>You own the content you create. You give us permission to show your public testimonials and results, with your consent, as described below.</p>
<h2>11. Community conduct</h2>
<p>Our community is a place for support and learning. Be respectful. Do not harass others, spam, promote unrelated offers, share other people's private information, post unlawful content, or share fake or misleading results. We may remove content or access if these rules are broken.</p>
<h2>12. Testimonials and results</h2>
<p>We share student results and testimonials only as they were provided to us, and we ask for permission to show them. They are individual experiences and are not typical. If you are featured and want something changed or removed, contact us at {EMAIL}.</p>
<h2>13. Third-party services and links</h2>
<p>The Services may link to or rely on third-party websites, platforms and tools, for example Meta, YouTube, Whop, payment providers and brand or campaign platforms. We do not control them and are not responsible for their content, availability or terms.</p>
<h2>14. Disclaimers</h2>
<p>To the fullest extent allowed by law, the Services are provided "as is" and "as available" without warranties of any kind, whether express or implied, including fitness for a particular purpose and non-infringement. We do not promise that the Services will be uninterrupted or error-free.</p>
<h2>15. Limitation of liability</h2>
<p>To the fullest extent allowed by law, we are not liable for any indirect, incidental, special, consequential or punitive damages, or for lost profits, lost income, lost opportunities or lost data, arising from your use of the Services. Our total liability for any claim related to the Services is limited to the amount you paid us for the Services in the {ph("e.g. 12")} months before the claim arose. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>16. Indemnity</h2>
<p>You agree to cover and hold us harmless from claims, losses and costs that come from your breach of these terms, your content, or your dealings with brands and platforms, to the extent the law allows.</p>
<h2>17. Suspension and termination</h2>
<p>We may suspend or end your access if you break these terms or if we reasonably believe your use harms us, the community or others. You can stop using the Services at any time, subject to the payment and refund terms above.</p>
<h2>18. Governing law and disputes</h2>
<p>These terms are governed by the laws of {LAW}. Any dispute will be handled by the courts of {ph("COURT / VENUE")}, unless the law where you live gives you the right to bring a claim somewhere else.</p>
<h2>19. Changes to these terms</h2>
<p>We may update these terms from time to time. The updated version applies from the date shown at the top of this page. If you keep using the Services after that date, you accept the changes.</p>
<h2>20. Contact</h2>
<p>Questions about these terms? Contact {CO} at {EMAIL}, {ADDR}.</p>
'''

PRIVACY = f'''
<h2>1. Who is responsible for your data</h2>
<p>{CO}, {ADDR} ("we", "us") is responsible for the personal data described in this policy. Contact us about privacy at {EMAIL}.</p>
<h2>2. What we collect</h2>
<h3>Information you give us</h3>
<ul><li><b>When you book a call or fill in a form:</b> your name, email address, phone number, social media handle, and your answers to our questions (for example about your job, goals and experience).</li>
<li><b>When you buy or join:</b> your contact details and billing details. Card details are handled by our payment provider and are not stored by us.</li>
<li><b>When you contact us or use the community:</b> your messages, and any content, screenshots or results you choose to share.</li></ul>
<h3>Information collected automatically</h3>
<ul><li>Technical data such as IP address, browser type, device, pages visited and referring website.</li>
<li>If you accept marketing cookies, data collected by advertising tools such as the Meta Pixel (for example page views and actions on our website) so we can measure and improve our ads.</li></ul>
<p>See our <a href="/cookies/">Cookie Policy</a> for details.</p>
<h2>3. Why we use your data and our legal basis</h2>
<table><tr><th>Purpose</th><th>Legal basis (EU / UK GDPR)</th></tr>
<tr><td>Respond to you, book and run calls, and provide the program</td><td>Performing a contract or steps you ask for before one</td></tr>
<tr><td>Take payments, keep financial records, meet legal duties</td><td>Legal obligation, contract</td></tr>
<tr><td>Send you updates and follow-ups about your booking and our offers by email, SMS or messages</td><td>Legitimate interests, or consent where the law requires it. You can opt out at any time</td></tr>
<tr><td>Measure and improve our website and ads</td><td>Consent (statistics and marketing cookies)</td></tr>
<tr><td>Keep our systems secure and prevent fraud or abuse</td><td>Legitimate interests</td></tr></table>
<h2>4. Who we share data with</h2>
<p>We share data only with service providers who help us run the business, and only as needed:</p>
<ul><li><b>Maxed</b> for booking, CRM and email or messaging.</li><li><b>Vercel</b> for website hosting.</li><li><b>Whop</b> for payments.</li><li><b>Meta Platforms, Inc.</b> for advertising and analytics, if you accept marketing cookies.</li><li><b>YouTube (Google)</b> for embedded videos, when you press play.</li><li><b>Supabase</b> stores our site analytics and code. {ph("OPEN QUESTION: do these analytics include visitor-level data, for example an IP address or visitor ID? If yes, describe it in section 2 and in the Cookie Policy")}</li><li>{ph("OPEN QUESTION: do OpenAI or GitHub process customer or visitor data? If yes, add them to this list. If not, delete this line")}</li><li>Professional advisers, for example accountants and lawyers, and authorities where the law requires.</li></ul>
<p>We do not sell your personal data for money. Some US state laws treat sharing data with advertising partners for targeted ads as a "sale" or "sharing". If that applies to you, you can opt out using the cookie settings link in the footer or by contacting us.</p>
<h2>5. International transfers</h2>
<p>Our providers may process data in countries outside your own, including the United States. Where required, we use safeguards such as Standard Contractual Clauses or other approved mechanisms.</p>
<h2>6. How long we keep your data</h2>
<p>We keep personal data only as long as we need it for the purposes above. These are the retention periods we propose to apply:</p>
<ul><li><b>Enquiries and leads:</b> 24 months after our last contact with you.</li><li><b>Customer records in our CRM:</b> 3 years after our customer relationship ends.</li><li><b>Marketing preferences:</b> until you unsubscribe. After that we keep a minimal record of your opt-out, so that we do not contact you again.</li></ul>
<p>{ph("OPEN QUESTION: confirm these periods are actually applied in our systems. Confirm how long the opt-out record is kept, and that this is consistent with the lead and customer deletion rules above")}</p>
<h2>7. Your rights</h2>
<p>Depending on where you live, you may have the right to access, correct or delete your personal data, restrict or object to how we use it, receive a copy in a portable format, withdraw consent at any time, and complain to your local data protection authority. If you are a California resident you also have rights under the CCPA/CPRA, including the right to know, delete, correct and opt out of the sale or sharing of your information, and we will not discriminate against you for using them. To make a request, email {EMAIL}. We may need to verify your identity first.</p>
<h2>8. Marketing messages</h2>
<p>You can unsubscribe from emails using the link in any email, and stop SMS or message follow-ups by replying STOP or telling us. We will still send necessary messages about a booking or purchase.</p>
<h2>9. Children</h2>
<p>Our Services are meant for adults. People under 18 can only take part together with a parent or legal guardian, who must be present on our first calls. We do not knowingly collect data from children without a parent or guardian involved. If you think a child has given us data without this, contact us and we will delete it.</p>
<h2>10. Security</h2>
<p>We use reasonable technical and organizational measures to protect your data. No online system is completely secure, so we cannot guarantee absolute security.</p>
<h2>11. Changes to this policy</h2>
<p>We may update this policy. The date at the top shows when it was last changed. For significant changes we will make that clear on this site.</p>
<h2>12. Contact</h2>
<p>Privacy questions or requests: {EMAIL}, {CO}, {ADDR}.</p>
'''

COOKIES = f'''
<h2>What are cookies?</h2>
<p>Cookies and similar technologies (such as local storage) are small pieces of data a website saves on your device. Some are needed for the site to work. Others help us understand how the site is used or show relevant ads.</p>
<h2>Your choices</h2>
<p>When you first visit, you can accept all, reject non-essential, or manage categories. Statistics and marketing are <b>off by default</b>. You can change your choice at any time:</p>
<p><button class="btn btn-ghost btn-sm" data-cookie-settings>Open cookie settings</button></p>
<h2>Categories we use</h2>
<table><tr><th>Category</th><th>What it does</th><th>Examples</th><th>Duration</th></tr>
<tr><td>Necessary</td><td>Remembers your cookie choice and keeps the site working. Always on.</td><td>ugck_consent_v1 (local storage, set by us)</td><td>Until you clear your browser data</td></tr>
<tr><td>Statistics</td><td>Anonymous data about how visitors use the site. Only after you accept.</td><td>Google Analytics</td><td>Until you clear your browser data</td></tr>
<tr><td>Marketing</td><td>Lets Meta measure and personalize our ads, and measure what happens after you click one. Only after you accept.</td><td>Meta Pixel (e.g. _fbp, _fbc)</td><td>Up to 90 days</td></tr>
<tr><td>Embedded video</td><td>Videos only load when you press play, using YouTube's privacy-enhanced mode. YouTube may then set its own cookies.</td><td>youtube-nocookie.com</td><td>Set by YouTube</td></tr></table>
<h2>Other websites we link to</h2>
<p>When you click "Book your call" or "Watch the free training" you move to other pages of ours (ugckickstarter.com and use.ugckickstarter.com) and to our booking tool, which may use their own cookies. Social platforms such as Instagram and YouTube have their own policies.</p>
<h2>Managing cookies in your browser</h2>
<p>You can also block or delete cookies in your browser settings. If you block necessary cookies, some parts of the site may not work.</p>
<h2>Contact</h2>
<p>Questions about cookies? Contact {CO} at {EMAIL}. See also our <a href="/privacy/">Privacy Policy</a>.</p>
'''

EARNINGS = f'''
<p><b>{EARNINGS_DISCLAIMER}</b></p>
<h2>What this means</h2>
<ul>
<li><b>No guarantees.</b> We do not promise or guarantee any specific income, number of brand deals, views, or financial result from UGC Kickstarter or from UGC in general.</li>
<li><b>Examples are not typical.</b> The screenshots, earnings figures, reviews and stories on this website, including those about Blaze Shetler himself, are real examples of individual experiences. They are not typical and are not a promise or prediction of what you will earn.</li>
<li><b>Results vary.</b> Many people who join earn little or nothing. Your results depend on factors such as your effort, consistency, skills, time available, starting point, outreach volume, the brands and campaigns available, and market conditions. Some people shown on this website had prior sales, business or content experience.</li>
<li><b>Figures can mean different things.</b> Amounts shown may be gross revenue, retainer values, expected or potential monthly amounts, or performance bonuses. They are not always net profit and they are not always income that was received in a single month. They are shown as the student reported them.</li>
<li><b>You are in business for yourself.</b> UGC creators are independent. You are responsible for your own expenses, taxes and decisions. There is always risk, including the risk of not earning your investment back.</li>
<li><b>Not advice.</b> We are not financial, tax or legal advisors, and nothing here is professional advice. Please speak to a qualified professional about your own situation.</li>
<li><b>Placement is not guaranteed.</b> We help place students on brand deals, but we cannot promise that any brand will work with you.</li>
</ul>
<h2>Testimonials</h2>
<p>Testimonials come from real students and are shared with their permission or from public community posts. They reflect each person's own experience, and no testimonial is a guarantee that you will get the same outcome. Students either recorded their testimonial freely with Blaze, or received free coaching calls in return.</p>
<p>Please also read our <a href="/terms/">Terms of Service</a>.</p>
'''

META = f'''
<p><b>{META_DISCLAIMER}</b></p>
<h2>About our use of Meta platforms</h2>
<p>UGC Kickstarter may advertise on, and share content through, platforms owned by Meta Platforms, Inc., including Facebook and Instagram. Our use of those platforms does not mean they endorse, sponsor or are affiliated with us, our products or our results.</p>
<p>Facebook, Instagram and related names and logos are trademarks of Meta Platforms, Inc. All other trademarks belong to their respective owners. Meta's names are used only to identify the platforms, and no endorsement is implied.</p>
<h2>Ads and tracking</h2>
<p>If you give us permission through our cookie settings, we may use the Meta Pixel to measure the results of our ads and to show you more relevant ads. You can change your choice at any time using the cookie settings link in the footer. See our <a href="/cookies/">Cookie Policy</a> and <a href="/privacy/">Privacy Policy</a>.</p>
<h2>Platform rules</h2>
<p>If you create or post content for brands, you are responsible for following each platform's rules and the law, including advertising disclosure rules for paid partnerships.</p>
<p>Please also read our <a href="/earnings-disclaimer/">Earnings Disclaimer</a>.</p>
'''

def build(write):
    items = [
     ("terms.html", "Terms of Service", "Terms of Service | UGC Kickstarter", "The terms that apply when you use the UGC Kickstarter website and services.",
      "Please read these terms carefully. They explain the rules for using our website and our coaching and community services.", TERMS),
     ("privacy.html", "Privacy Policy", "Privacy Policy | UGC Kickstarter", "How UGC Kickstarter collects, uses and protects your personal data.",
      "This policy explains what personal data we collect, how we use it and what choices you have.", PRIVACY),
     ("cookies.html", "Cookie Policy", "Cookie Policy | UGC Kickstarter", "The cookies and similar technologies used on the UGC Kickstarter website, and how to control them.",
      "This policy explains which cookies and similar technologies we use and how you can control them.", COOKIES),
     ("earnings-disclaimer.html", "Earnings Disclaimer", "Earnings Disclaimer | UGC Kickstarter", "Results are not typical. Read the UGC Kickstarter earnings disclaimer.",
      "Please read this before relying on any result, number or testimonial on this website.", EARNINGS),
     ("meta-disclaimer.html", "Meta Disclaimer", "Meta Disclaimer | UGC Kickstarter", "UGC Kickstarter is not endorsed by, affiliated with or associated with Meta Platforms, Inc.",
      "Our relationship with Meta, Facebook and Instagram.", META),
    ]
    for fname, h1, title, desc, intro, inner in items:
        write(fname, page(fname, title, desc, wrap(h1, intro, inner)))
