# Pain-point poster campaign: LinkedIn and Facebook

There are 12 feed posters, three for each GEMIS brand, rebuilt on the redesigned websites.
Each poster starts with a problem the reader already has. The service comes second, as the fix.

![Contact sheet](export/contact-sheet.jpg)

| | |
|---|---|
| **Format** | 4:5 portrait, 2160 × 2700 px (2× the 1080 × 1350 feed spec). One file works for both LinkedIn and Facebook feeds. |
| **Files** | `export/<brand>/*.jpg` are ready to upload. `src/<brand>/*.html` are the editable sources. |
| **Rebuild** | Run `node render.js`, then `python3 to-jpg.py`. Playwright and Pillow must be installed. |

---

## 1. Creative strategy

### How each poster works
Every poster follows the same order: **Problem, Agitation, Solution**.

1. **Name the pain in the reader's own words.** "Where are we on the Sandton roof??" is a line they have sent themselves. "Seamless job management" is not.
2. **Show the evidence.** Each poster shows the actual mess: the triplicate record, the `_FINAL_v7_USE THIS ONE.xlsx` file, the stale quote, the support inbox.
3. **A human hand marks the problem.** Someone has circled, struck through, tallied or stuck a note on it.
4. **One line of resolution, one proof point and one CTA.** Nothing else is added.

### Who each poster is for
Each poster speaks to one role, and the role is printed in the top-right tag. That lets you target each LinkedIn ad set by job function or seniority to match the line.

### The "human hand" device
This came out of the research (sources below). Design in 2026 is moving away from glossy, generic AI imagery and toward visible marks of a person. Here that means pen and marker annotations drawn with rough.js, handwriting in Caveat and Permanent Marker, sticky notes, and print grain. Every brand also uses real material:

- **GEMIS Tech:** real alumni portraits taken from the testimonial videos, with their quotes word for word.
- **ManaGEM:** real product screens.
- **GEMIS Tech:** real photos of Jordan Wine Estate.

Each brand marks things in its own way:

| Brand | Hand device | Why |
|---|---|---|
| GEMIS | Red pen on records and process | The sharp-eyed auditor going over your systems |
| ManaGEM | Site-marker yellow | The paint contractors actually mark site work with |
| GEMIS Tech | Wine fountain-pen margin notes | Fits the senior, editorial, wine-estate setting |
| Studio | Designer redlines: pink marker, tally marks, sticky notes | How designers mark up a critique |

### Brand fidelity
All tokens were taken from the live, redesigned sites on 10 Dec 2026:

| Brand | Site | Palette | Type | Motif |
|---|---|---|---|---|
| GEMIS | gemis.co.za | navy `#16395e` / `#0b2642`, steel `#96bbd5` | Montserrat Light caps + Inter | wireframe isometric cubes, square buttons |
| ManaGEM | product site | navy `#0B1222`, gem teal `#00BFA6` / `#5EEAD4` | Outfit + IBM Plex Mono | real app screens, pill CTA |
| GEMIS Tech | gemis.tech | navy, limestone `#f3eee5`, wine `#7b2233` / `#c25566` | Fraunces + Source Sans 3 | estate photography, navy panel over photo |
| Studio | gemis.co.za/studio | paper `#f5f6f8`, ink `#16161a`, pink `#ff1f7a`, orange `#ff7a12` | Manrope ExtraBold + JetBrains Mono | faceted triangle shards, pink pill CTA |

---

## 2. The posters and their copy

Each LinkedIn caption is written so the first ~150 characters (the part shown before "see more") restate the pain. Each Facebook caption is the shorter version.

### GEMIS (custom business software) · CTA: Book a discovery session · gemis.co.za

**01 · Double capture** · *for Operations Directors*
> **Poster:** "Your team captures every job three times."
>
> **LinkedIn:** Once in the spreadsheet. Again in accounting. Once more in the WhatsApp group.
> Every week, someone on your payroll is retyping work that's already done, and every retype is a chance for R48 500 to become R45 800.
> We connect the systems you already run, so a job is captured once and trusted everywhere. 50+ systems in production, built and supported in Cape Town since 2014.
> Book a discovery session → gemis.co.za
>
> **Facebook:** Same job. Same amount. Typed in three times by three people. Let's fix that → gemis.co.za

**02 · The spreadsheet** · *for Managing Directors*
> **Poster:** "Your business outgrew the spreadsheet years ago."
>
> **LinkedIn:** If your shared drive has a file called JOBS_FINAL_v7_USE THIS ONE.xlsx, you already know.
> Spreadsheets are great until three people need the truth at once. Trans Hex Group went from a weeks-long report to one click.
> Custom business software, built around how your business actually works, not the other way round.
>
> **Facebook:** Which one is the real file? If you have to ask, it's time → gemis.co.za

**03 · The system nobody will touch** · *for business owners*
> **Poster:** "The developer left in 2019. The system still runs your business."
>
> **LinkedIn:** Every company has one: the system only one person understood, and they've moved on.
> You don't need a risky big-bang rewrite. We modernise ageing systems in stages, with no lost history, and then we stay. Some of our clients have been with us for over a decade.
>
> **Facebook:** "DO NOT TOUCH, only Johan knows how it works." Sound familiar? → gemis.co.za

### ManaGEM (job management) · CTA: Start your free trial · 14 days, no card

**01 · Group chat** · *for contractors and service teams*
> **Poster:** "Stop running jobs from the group chat."
>
> **LinkedIn:** "Where are we on the Sandton roof??" If that question gets answered in WhatsApp, the job isn't being managed, it's being chased.
> ManaGEM puts every enquiry, quote, job and invoice on one record, so the office can see job status without asking anyone.
> "We used to chase job status on WhatsApp and spreadsheets. Now the office sees every quote, job and invoice in one place." (Ops manager, waterproofing contractor, Gauteng)
>
> **Facebook:** The answer to "where's the job at?" shouldn't live in a group chat. Try ManaGEM free for 14 days.

**02 · Forgot the invoice** · *for owners who run their own debtors*
> **Poster:** "Finished the job. Forgot the invoice."
>
> **LinkedIn:** How much finished work is unbilled or overdue right now? If it takes you more than ten seconds to answer, it's costing you.
> In ManaGEM you invoice straight from the job, see debtors aged by customer, and every invoice posts to Sage or Xero.
>
> **Facebook:** You did the work. Get paid for it. ManaGEM: 14 days free, no card needed.

**03 · Old prices** · *for waterproofing and roofing contractors*
> **Poster:** "You quoted on last year's prices. Your margin paid the difference."
>
> **LinkedIn:** Membrane went up. Your quote template didn't. ManaGEM quotes from your own product list on today's costs, adds VAT, and sends a PDF before you leave site.
>
> **Facebook:** Old price list = thinner margin. Quote on today's costs with ManaGEM.

### GEMIS Tech: AI Advantage retreat · CTA: Reserve your seat · gemis.tech

All three carry: **13–14 January 2027 · Jordan Wine Estate, Stellenbosch · R9,999 excl. VAT**

**01 · Financial Services track** · *for financial advisers*
> **Poster:** "Another Record of Advice. Another evening gone."
>
> **LinkedIn:** Every needs analysis and Record of Advice is different for every client, and that's why they eat your evenings.
> In two hands-on days you'll build them with AI as your analytical co-pilot: scenario comparisons, annuity models, RoA drafts. You verify the inputs, apply your judgement and sign.
> "I came completely blank about AI … The two-day course … made things so much easier and usable and user friendly." (Louis Mannie, Registered Financial Advisor)
>
> **Facebook:** Get your evenings back. Two days, your real client work, no tech background needed.

**02 · Executive Insight track** · *for business owners and managers*
> **Poster:** "Still waiting weeks for a consultant's two-page draft?"
>
> **LinkedIn:** "Normally we pay consultants and we can sometimes wait weeks … within minutes, I had a health and safety draft, which we then tweaked a little bit." (Greg van Heerden, Owner, Over-All Contracting)
> Two days building your own board packs, dashboards, policies and weekly reports with AI, on your real business documents.
>
> **Facebook:** Weeks became minutes. Two days at Jordan Wine Estate.

**03 · Expertise to Advisory track** · *for board members and directors*
> **Poster:** "Management says 'AI strategy.' Do you know what to ask?"
>
> **LinkedIn:** AI is on every board agenda. Few directors feel equipped to challenge what's put in front of them.
> "I'll be honest, I arrived sceptical … As a board member, that matters. I can ask better questions, engage properly with management on AI." (Kevin Patel, Non-executive director, former CEO Premier Fishing SA)
>
> **Facebook:** Ask better questions about AI. Two days, Stellenbosch.

### GEMIS Studio (product and interface design) · CTA: Book a teardown · gemis.co.za/studio

**01 · Support tickets** · *for product owners and heads of digital*
> **Poster:** "Your support inbox is full of 'How do I…?'"
>
> **LinkedIn:** That isn't a training problem. It's a design problem, and every ticket costs money.
> Product Teardown: a senior designer sits with your product for five days and returns what's actually wrong, ranked by impact, plus five screens redesigned. R6,500 excl. VAT, credited in full if you continue within 60 days.
>
> **Facebook:** Same 3 screens, every week, generating the same tickets. Book a 5-day Teardown.

**02 · The workaround** · *for teams stuck with internal systems*
> **Poster:** "Your team built a spreadsheet to avoid the system you paid for."
>
> **LinkedIn:** When staff keep a shadow Excel, the system has an adoption problem, not a people problem.
> Interface Refresh Sprint: up to 12 of the screens that matter most, redesigned in two weeks to a developer-ready, WCAG 2.2 AA standard. Starts with a 5-day Teardown that fixes scope and price in writing.
>
> **Facebook:** "Just use the Excel. Trust me." We can fix that.

**03 · The stalled redesign** · *for founders and product leads*
> **Poster:** "The redesign looked great. Nine months ago."
>
> **LinkedIn:** A beautiful file that never ships is the most expensive design you'll ever pay for.
> GEMIS Studio designs the screen and builds what it designs, under one roof. Developer handoff in every price, plus 30 days of aftercare.
>
> **Facebook:** Designed to be built. Not to sit in a design file.

---

## 3. Research that shaped this

- **One message per ad.** B2B LinkedIn guidance says the best ads are "almost uncomfortably simple": one headline, one visual, one message. The first ~150 characters carry the post. ([Factors.ai](https://www.factors.ai/blog/linkedin-ad-copy-best-practices), [Factors.ai B2B templates](https://www.factors.ai/blog/linkedin-ad-example-b2b-templates))
- **Avoid "best-practice beige".** Over-optimised B2B creative blends into the feed. ([Search Engine Land](https://searchengineland.com/b2b-paid-social-creative-optimization-454162))
- **Problem-first copy (PAS).** Basecamp's "Before Basecamp" approach shows the reader you know what's going on inside their head. Monday.com's ads open on the chaos. ([HubSpot](https://blog.hubspot.com/marketing/copywriting-examples), [Demand Curve](https://www.demandcurve.com/blog/copywriting-examples))
- **The Economist's red posters.** An ownable format, one witty line about the *reader* rather than the product, and restraint with imagery. ([D&AD](https://www.dandad.org/work/d-ad-awards-archive/the-world-revolves), [Dave Dye](https://davedye.com/2014/01/20/the-economist-venn), [Creative Review](https://www.creativereview.co.uk/sydney-agency-cocogun-creates-new-economist-campaign/))
- **"Proof of hand" trend, 2026.** Hand-drawn marks, scrawled annotations and visible imperfection are a reaction against the glossy AI look. ([Creative Bloq](https://www.creativebloq.com/art/illustration/messy-meaningful-and-made-by-humans-the-biggest-illustration-trends-for-2026), [Studio 2AM](https://studio2am.co/blogs/news/proof-of-hand-why-designers-are-reaching-for-imperfection-in-2026), [Orbit Studios](https://orbitstudios.substack.com/p/handdrawn-hightech-why-imperfection))

---

## 4. Check before publishing

- **ManaGEM URL.** Posters print `managem.co.za`. The product app runs at `app.managem.co.za`, but the marketing site was reviewed at a GitHub Pages address. Confirm which public URL to use.
- **GEMIS Tech date.** The posters show the 13–14 Jan 2027 retreat. Swap in the next open date once it fills (later dates: 27–28 Jan, 10–11 Feb, 24–25 Feb, 10–11 Mar).
- **Testimonials.** The quotes and portraits come from the alumni videos on gemis.tech and are used word for word. Confirm the three alumni are happy to appear in paid ads, not just on the website.
- **Illustrative content.** Chat messages, job amounts, file names, the "Johan" sticky note, the quote line items and the support tickets are invented to illustrate each pain. They are not client data. The ManaGEM screens are the product's own demo data.
- **Studio prices** (R6,500 Teardown, 60-day credit) come from gemis.co.za/studio on 10 Dec 2026.

---

## 5. GEMIS Facebook cover (banner)

![GEMIS Facebook cover](export/banners/gemis-facebook-cover.png)

- **File:** `export/banners/gemis-facebook-cover.png`, 1640 × 624 px. This is Facebook's recommended cover size. It is kept as PNG because Facebook compresses text-heavy covers less when they are PNG.
- **Safe zone:** desktop shows the whole cover, but mobile crops the sides to roughly the centre 1110 px. All text sits inside that centre area. The wireframe cubes on the sides are decoration only.
- **Idea:** the three GEMIS pains are crossed out in red pen: double capture, spreadsheet chaos, systems nobody will touch. The site's own line then gets a proof-reader's caret that inserts the handwritten word "actually": *"Business software built around how your business ^actually works."*
- **Source:** `src/banners/gemis-facebook-cover.html`. Rebuild with `node render.js banners`.
