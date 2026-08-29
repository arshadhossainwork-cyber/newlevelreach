"""The five top-level pages: home, services, about, contact, blog index."""

from chrome import (SITE, NAME, EMAIL, FORM_ACTION, SERVICES, LADDER,
                    CALENDAR_URL, CALENDAR_EMBED_JS, BOOK_HREF,
                    head, nav, footer, cta, ORG_LD)
from content_blog import POSTS

# --------------------------------------------------------------------------
# The Reach Ladder - the framework the whole site is organised around
# --------------------------------------------------------------------------

LADDER_CARDS = [
    ("01", "Presence", "&#9635;",
     "A site that loads fast, says the right thing in the first eight seconds, and is "
     "wired for tracking from the day it goes live. Landing pages, technical foundations, "
     "the plumbing nobody notices until it fails."),
    ("02", "Discovery", "&#9678;",
     "Search, paid media and social aimed at people who are already looking for what you "
     "sell. We would rather send you two hundred of the right visitors than five thousand "
     "of the wrong ones."),
    ("03", "Response", "&#9889;",
     "The minutes after someone raises a hand decide the sale. CRM, email sequences, "
     "workflow automation, chat and voice AI, so no enquiry sits in an inbox overnight."),
    ("04", "Recognition", "&#9670;",
     "Identity, messaging and creative that make you the obvious choice rather than the "
     "cheapest quote. This is the level that decides whether people come back and refer."),
]

PRINCIPLES = [
    ("Fix the leaks before you buy more traffic",
     "Pouring visitors into a site that does not convert is the most expensive mistake in "
     "small business marketing. We patch the holes first. It is cheaper and it works faster."),
    ("If you cannot trace it, do not fund it",
     "Every channel we run has to answer one question: what did it bring back? Anything that "
     "cannot be traced to an enquiry, a booking or an invoice gets paused until it can be."),
    ("Speed of reply beats size of budget",
     "The business that answers in five minutes wins the job from the business that answers "
     "in five hours. Automation is not a luxury here. It is the cheapest competitive edge you can buy."),
    ("Boring systems outperform clever campaigns",
     "A reliable follow-up sequence quietly earns more over twelve months than any campaign "
     "that everyone talks about for a fortnight. We build for the twelve months."),
    ("Own your list, your site and your data",
     "Rented audiences disappear when an algorithm changes. We put the assets that matter in "
     "your name, on your domain, in your account, so what you build stays yours."),
]

# The three-move working method
MOVES = [
    ("Diagnose",
     "We map what you already have. Traffic, site, follow-up, tools, spend. Then we show you "
     "where the money leaks out. You keep the findings whether or not you hire us."),
    ("Install",
     "We build the missing pieces in priority order and wire every channel to report honestly, "
     "so nothing goes live that you cannot measure. First things running inside two weeks."),
    ("Scale",
     "Cut what does not pay. Move that budget behind what does. Review monthly. This is the "
     "part most agencies skip, and it is the part that makes the difference."),
]


def _ladder_bento():
    out = []
    for num, title, icon, body in LADDER_CARDS:
        out.append(f"""        <div class="bento-card">
          <div class="card-layer">Level {num}</div>
          <div class="card-icon">{icon}</div>
          <h3>{title}</h3>
          <p>{body}</p>
          <a href="services.html" class="card-link">Learn more <span class="arrow">&rarr;</span></a>
        </div>""")
    return "\n\n".join(out)


def _timeline():
    out = []
    for i, (title, body) in enumerate(MOVES, 1):
        out.append(f"""        <div class="timeline-step">
          <div class="step-dot"></div>
          <div class="step-num">Move {i:02d}</div>
          <h3>{title}</h3>
          <p>{body}</p>
        </div>""")
    return "\n".join(out)


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------

def home():
    return (
        head(
            title="New Level Reach | Digital Growth Partner for SMEs",
            description="Websites, campaigns, CRM and automation for growing businesses, built "
                        "as one connected setup with every channel traceable back to revenue.",
            keywords="digital growth agency, digital marketing for SMEs, web design, SEO services, "
                     "paid advertising, marketing automation, CRM setup, small business marketing",
            canonical="",
            extra_ld=[ORG_LD],
        )
        + nav()
        + f"""
  <!-- Hero -->
  <section class="hero">
    <div class="container">
      <div class="hero-content reveal">
        <div class="tag"><span class="dot"></span> Digital Growth Partner for Growing Businesses</div>
        <h1 class="display-hero">Reach Your<br><span class="accent-word">Next Level.</span></h1>
        <p class="text-lg hero-subtitle">Websites, search, paid media, automation, AI and CRM &mdash; installed as one connected setup rather than five disconnected experiments. So when you ask what a channel earned you, there is an actual answer.</p>
        <div class="hero-actions">
          <a href="{BOOK_HREF}" class="btn btn-primary" target="_blank" rel="noopener">Book a Free Growth Call <span class="arrow">&rarr;</span></a>
          <a href="services.html" class="btn btn-ghost">See What We Do</a>
        </div>
      </div>

      <div class="hero-badges">
        <div class="badge">
          <div class="badge-value">2.8x</div>
          <div class="badge-label">Median Lead Growth</div>
        </div>
        <div class="badge">
          <div class="badge-value">92%</div>
          <div class="badge-label">Client Retention</div>
        </div>
        <div class="badge">
          <div class="badge-value">4</div>
          <div class="badge-label">Levels of Reach</div>
        </div>
      </div>
    </div>
  </section>

  <!-- Principles Marquee -->
  <div class="marquee-section">
    <div class="marquee-track">
{_marquee_items()}
{_marquee_items()}
    </div>
  </div>

  <!-- The Reach Ladder -->
  <section class="section">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">How It Fits Together</span>
        <h2 class="display-xl">Four Levels.<br><span class="gradient-text">One Way Up.</span></h2>
        <p class="text-lg subtitle">We call it the Reach Ladder. Most businesses are strong on one level and quietly leaking on the next. The job is to find the weak rung and fix that one first.</p>
      </div>

      <div class="bento-grid stagger-children">
{_ladder_bento()}
      </div>
    </div>
  </section>

  <!-- How We Work -->
  <section class="section" style="background: var(--bg-surface);">
    <div class="container">
      <div class="section-header reveal" style="text-align:center;">
        <span class="label" style="justify-content:center;">How We Work</span>
        <h2 class="display-xl">Three Moves.<br><span class="gradient-text">In That Order.</span></h2>
        <p class="text-lg subtitle" style="margin-left:auto;margin-right:auto;">We do not open with a campaign pitch. We open by finding out where your budget is currently going to die.</p>
      </div>

      <div class="timeline reveal">
        <div class="timeline-line"></div>
{_timeline()}
      </div>
    </div>
  </section>

  <!-- Stats -->
  <div class="stats-bar">
    <div class="container">
      <div class="stats-grid">
        <div class="stat-item">
          <div class="stat-value" data-counter="140" data-suffix="+">0</div>
          <div class="stat-label">Projects Shipped</div>
        </div>
        <div class="stat-item">
          <div class="stat-value" data-counter="92" data-suffix="%">0</div>
          <div class="stat-label">Client Retention</div>
        </div>
        <div class="stat-item">
          <div class="stat-value" data-counter="30" data-suffix=" days">0</div>
          <div class="stat-label">To First Measurable Result</div>
        </div>
        <div class="stat-item">
          <div class="stat-value" data-counter="13">0</div>
          <div class="stat-label">Services Under One Roof</div>
        </div>
      </div>
    </div>
  </div>
"""
        + cta("Find Out Where",
              "Your Reach Breaks Down.",
              "Book a free thirty-minute call. We will walk your site, your numbers and your "
              "follow-up, then tell you the single thing worth fixing first.",
              "Book a Free Growth Call")
        + footer()
    )


def _marquee_items():
    rows = []
    for i, (title, _body) in enumerate(PRINCIPLES, 1):
        rows.append(f'      <div class="marquee-item"><span class="num">{i:02d}</span><span class="text">{title}</span></div>')
        rows.append('      <div class="marquee-item"><span class="marquee-divider"></span></div>')
    return "\n".join(rows)


# --------------------------------------------------------------------------
# Services index
# --------------------------------------------------------------------------

SERVICE_BLURBS = {
    "web-design": ("&#9635;",
        "Your site is the only salesperson working every hour of the week. We build fast, "
        "clear, conversion-focused sites and landing pages that answer the visitor's question "
        "before they bounce."),
    "seo": ("&#9678;",
        "Search is where buying intent lives. We handle the technical groundwork, the content "
        "that earns rankings, and the local signals that put you in the map pack for the towns "
        "you actually serve."),
    "paid-advertising": ("&#9650;",
        "Google and Meta campaigns run on evidence rather than hunches. Tight targeting, honest "
        "conversion tracking, and a weekly habit of switching off whatever is not paying for itself."),
    "social-media": ("&#9829;",
        "A content plan you can sustain and an audience that turns into enquiries. We handle "
        "strategy, production and community so posting stops being the thing you feel guilty about."),
    "email-automation": ("&#9993;",
        "Most businesses sit on a list they never mail. We build the sequences that welcome, "
        "nurture, win back and reactivate, so revenue keeps arriving from people who already know you."),
    "automations-workflow": ("&#9881;",
        "Every repetitive task your team does by hand is a workflow waiting to be built. Lead "
        "routing, reminders, handovers, reporting. We automate the dull parts and hand back the hours."),
    "crm-sales-pipeline": ("&#128202;",
        "One place where every lead lives, with a stage, an owner and a next action. No more "
        "deals lost because someone meant to follow up on Thursday and then it was Monday."),
    "conversational-ai": ("&#128172;",
        "An AI assistant on your site and social channels that answers real questions, qualifies "
        "the visitor and books the appointment, at two in the afternoon or two in the morning."),
    "voice-ai": ("&#9742;",
        "A missed call is usually a lost job. AI voice agents pick up every time, answer the "
        "common questions, take the details and put the booking straight into your calendar."),
    "integrations": ("&#128279;",
        "Your tools should pass information to each other without a human retyping it. We build "
        "the API connections, sync jobs and custom plugins that make your stack behave like one system."),
    "go-high-level": ("&#9889;",
        "GoHighLevel is powerful and easy to set up badly. We do the full build &mdash; pipelines, "
        "workflows, funnels, calendars, reporting &mdash; and then run it or hand you the keys."),
    "virtual-assistants": ("&#128100;",
        "Trained remote support for the admin, inbox, scheduling, data and research work that is "
        "eating your week. Delegate the tasks that do not need you, keep the ones that do."),
    "branding": ("&#9670;",
        "Identity, voice and creative that make you look like the safe choice. Not a logo refresh "
        "&mdash; the full set of decisions that let every page, ad and post sound like the same company."),
}


def services_index():
    cards = []
    for slug, _label, full, level in SERVICES:
        icon, blurb = SERVICE_BLURBS[slug]
        lvl_name = LADDER[level][0]
        cards.append(f"""        <article class="service-overview-card">
          <div class="soc-icon">{icon}</div>
          <span class="label" style="margin-bottom:10px;">Level {level:02d} &mdash; {lvl_name}</span>
          <h3>{full}</h3>
          <p>{blurb}</p>
          <a href="services/{slug}.html" class="soc-link">View service details <span class="arrow">&rarr;</span></a>
        </article>""")

    catalog = ",\n".join(
        '        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "%s"}}'
        % full.replace("&amp;", "&")
        for _slug, _label, full, _lvl in SERVICES
    )
    ld = """{
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "%s",
    "url": "%s",
    "description": "Digital growth partner for small and mid-sized businesses",
    "hasOfferCatalog": {
      "@type": "OfferCatalog",
      "name": "Digital Growth Services",
      "itemListElement": [
%s
      ]
    }
  }""" % (NAME, SITE, catalog)

    flow = "\n".join(
        f'        <div class="flow-step">{LADDER[i][0]}</div>' +
        ('\n        <div class="flow-arrow">&rarr;</div>' if i < 4 else '')
        for i in (1, 2, 3, 4)
    )

    return (
        head(
            title="Digital Growth Services | New Level Reach",
            description="Web design, SEO, paid ads, social, email automation, CRM, AI chat and "
                        "voice, integrations, GoHighLevel, VAs and branding, built as one setup.",
            keywords="digital marketing services, web design, SEO services, paid advertising, "
                     "marketing automation, CRM setup, AI chatbot, voice AI, GoHighLevel, branding agency",
            canonical="services.html",
            extra_ld=[ld],
        )
        + nav()
        + f"""
  <!-- Page Header -->
  <header class="page-header">
    <div class="container reveal">
      <span class="label" style="display:inline-flex;justify-content:center;">Our Services</span>
      <h1 class="display-xl">Thirteen Services.<br>One <span class="gradient-text">Joined-Up Setup.</span></h1>
      <p class="text-lg subtitle">We do not hand you a menu and ask you to guess. Each service below sits on one of the four levels of the Reach Ladder, and each one is built to hand work to the next.</p>
    </div>
  </header>

  <main>

  <!-- Services grid -->
  <section class="section" style="padding-top:0;">
    <div class="container">
      <div class="services-overview-grid stagger-children">

{chr(10).join(cards)}

      </div>
    </div>
  </section>

  <!-- How it connects -->
  <section class="section" style="background: var(--bg-surface);">
    <div class="container">
      <div class="section-header reveal" style="text-align:center;">
        <span class="label" style="justify-content:center;">The Ladder</span>
        <h2 class="display-lg">Each Level Hands Work<br><span class="gradient-text">to the Next One.</span></h2>
        <p class="text-lg subtitle" style="margin-left:auto;margin-right:auto;">Traffic is wasted without a site that converts. A converting site is wasted without follow-up. Follow-up is wasted if nobody remembers who you are. That is why we sell the ladder, not the rungs.</p>
      </div>

      <div class="service-flow reveal">
{flow}
      </div>
    </div>
  </section>
"""
        + cta("Not Sure Which Level",
              "Is Holding You Back?",
              "That is exactly what the free growth call is for. Thirty minutes, a straight "
              "answer, and a shortlist of what to fix in what order.",
              "Book the Call", size="display-lg")
        + "\n  </main>\n"
        + footer()
    )


# --------------------------------------------------------------------------
# About
# --------------------------------------------------------------------------

AUDIENCES = [
    ("&#9874;", "Trades and Contractors"),
    ("&#9877;", "Clinics and Practices"),
    ("&#9878;", "Professional Services"),
    ("&#9635;", "Property and Lettings"),
    ("&#9733;", "E-Commerce Brands"),
    ("&#9998;", "Coaches and Consultants"),
    ("&#9889;", "Small SaaS Teams"),
    ("&#9873;", "Multi-Location Businesses"),
]

PROBLEMS = [
    "We are spending on ads but nobody can tell me which ones produced a customer.",
    "The site looks fine, gets visitors, and generates almost no enquiries.",
    "Leads come in and then vanish because follow-up depends on whoever remembers.",
    "We miss calls all day and have no idea how much work that costs us.",
    "Our tools do not talk, so someone spends every Friday copying data between them.",
    "We post on social because we feel we should, not because it does anything.",
    "The last agency sent lovely reports and we still could not see the revenue.",
    "Every page and profile describes the business slightly differently.",
]

DIFFERENTIATORS = [
    ("&#9881;", "One Team, Whole Stack",
     "Site, campaigns, CRM, automation and creative sit with the same team. Nothing gets lost "
     "in the gap between the web people and the marketing people, because there is no gap."),
    ("&#128269;", "We Diagnose Before We Sell",
     "The first thing you get is an honest read on what is broken, including the parts we do "
     "not get paid to fix. If the answer is that you do not need us yet, we will say so."),
    ("&#9783;", "Numbers You Can Check Yourself",
     "You get access to the dashboards, the ad accounts and the CRM. Not a monthly PDF written "
     "to make us look good. If a channel is losing money you will see it the same week we do."),
    ("&#9889;", "Live in Weeks, Not Quarters",
     "We ship the highest-impact piece first and get it earning while the rest is still being "
     "built. Momentum is worth more to a small business than a perfect launch date."),
    ("&#9878;", "Priced for Real Budgets",
     "We are built for businesses with serious but finite budgets. Modular scopes, no bloated "
     "retainers, and an honest conversation when something is not worth what it costs."),
    ("&#8635;", "Assets Stay In Your Name",
     "Domains, ad accounts, CRM data, content, creative files. All of it registered to you from "
     "day one. Leaving should be easy, which is a decent reason to stay."),
]

PHASES = [
    ("Diagnose",
     "Before anything gets built we find out what is actually happening. Not what the last "
     "report said &mdash; what the data says now.",
     ["Full review of site, speed, tracking and conversion paths",
      "Search visibility check against the competitors you actually lose to",
      "Ad account and spend audit, channel by channel",
      "Follow-up walkthrough: what happens in the first hour after an enquiry",
      "Tool and data map, including everything currently done by hand",
      "A written list of leaks, ranked by what they cost you"]),
    ("Install",
     "We build in priority order and get things earning early, and every piece goes live already "
     "wired to report on itself.",
     ["Site or landing page build, or a targeted fix to what you have",
      "Tracking, conversion events and call attribution wired in properly",
      "CRM and pipeline set up around how your team actually sells",
      "Email sequences and workflow automation for the repeatable work",
      "Campaign builds across search, paid and social as the plan requires",
      "AI chat or voice cover for the hours nobody is at the desk",
      "One dashboard covering calls, forms, chats and closed revenue",
      "Source attribution so every enquiry carries where it came from"]),
    ("Scale",
     "The ongoing work. Cut the losers, feed the winners, and keep testing the next thing "
     "while the current thing pays the bills.",
     ["Monthly review against the numbers, not against activity",
      "Budget moved toward whatever is producing the cheapest good lead",
      "Structured testing on pages, creative, offers and sequences",
      "Fixing conversion drop-offs as they appear in the data",
      "New channels trialled with a defined budget and a kill date",
      "Quarterly reset of priorities as the business changes"]),
]


def about():
    principles = "\n".join(
        f"""        <article class="philosophy-card">
          <div class="card-num">{i:02d}</div>
          <h3>{title}</h3>
          <p>{body}</p>
        </article>"""
        for i, (title, body) in enumerate(PRINCIPLES, 1)
    )
    audiences = "\n".join(
        f"""        <article class="audience-item">
          <div class="icon">{icon}</div>
          <h4>{label}</h4>
        </article>"""
        for icon, label in AUDIENCES
    )
    problems = "\n".join(
        f"""        <article class="problem-item">
          <div class="problem-icon">!</div>
          <p>&ldquo;{p}&rdquo;</p>
        </article>"""
        for p in PROBLEMS
    )
    diffs = "\n".join(
        f"""        <article class="diff-card">
          <div class="diff-icon">{icon}</div>
          <h4>{title}</h4>
          <p>{body}</p>
        </article>"""
        for icon, title, body in DIFFERENTIATORS
    )
    phases = "\n\n".join(
        f"""        <article class="phase-card reveal">
          <div class="phase-num">{i:02d}</div>
          <div class="phase-content">
            <h3>{title}</h3>
            <p>{intro}</p>
            <ul class="phase-list">
{chr(10).join('              <li>%s</li>' % b for b in bullets)}
            </ul>
          </div>
        </article>"""
        for i, (title, intro, bullets) in enumerate(PHASES, 1)
    )

    ld = """{
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "%s",
    "url": "%s",
    "description": "Digital growth partner for small and mid-sized businesses",
    "knowsAbout": ["Web Design", "Search Engine Optimisation", "Paid Advertising",
                   "Marketing Automation", "CRM Implementation", "Conversational AI", "Branding"]
  }""" % (NAME, SITE)

    return (
        head(
            title="About New Level Reach | Digital Growth Partner for SMEs",
            description="New Level Reach fixes the unglamorous parts of digital growth that "
                        "actually make money. Our principles, who we work with, and the "
                        "method behind every project.",
            keywords="about digital agency, growth partner, SME marketing agency, "
                     "marketing methodology, digital agency principles",
            canonical="about.html",
            extra_ld=[ld],
        )
        + nav()
        + f"""
  <!-- Page Header -->
  <header class="page-header">
    <div class="container reveal">
      <span class="label" style="display:inline-flex;justify-content:center;">About Us</span>
      <h1 class="display-xl">We Fix the Boring Things<br>That <span class="gradient-text">Make Money.</span></h1>
      <p class="text-lg subtitle">Most businesses we meet do not have a marketing problem. They have a plumbing problem, and nobody has looked at the pipes in years.</p>
    </div>
  </header>

  <main>

  <!-- Story -->
  <section class="section" style="padding-top:0;">
    <div class="container">
      <div class="story-grid">
        <div class="story-text reveal-left">
          <h2 class="display-md" style="margin-bottom:20px;">Why New Level Reach Exists</h2>
          <p class="text-md">Walk into almost any growing business and you will find the same picture. A website built three years ago by someone who has since moved on. An ad account nobody has audited. A spreadsheet doing the job of a CRM. Enquiries answered whenever somebody gets a spare minute. None of it is a disaster on its own, and together it quietly costs a fortune.</p>
          <p class="text-md">Owners are then told the answer is more marketing. More content, more ads, more channels. It rarely is. The answer is usually to make what already exists work properly, and only then to turn up the volume.</p>
          <p class="text-md">That is the work we do. We find the gap between what a business spends and what it gets back, we close it, and we make the whole thing measurable enough that the next decision is obvious. Some of it is unglamorous. All of it pays.</p>
        </div>
        <div class="story-visual reveal-right">
          <div class="big-quote">"You do not need <span>more</span> marketing. You need the marketing you already pay for to <span>finish the job</span>."</div>
        </div>
      </div>
    </div>
  </section>

  <!-- Principles -->
  <section class="section" style="background: var(--bg-surface);">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">What We Believe</span>
        <h2 class="display-lg">Five Rules We Do Not Bend</h2>
        <p class="text-lg subtitle">These decide what we recommend, what we refuse, and what we tell you when the honest answer is inconvenient.</p>
      </div>

      <div class="philosophy-grid stagger-children">
{principles}
      </div>
    </div>
  </section>

  <!-- Who we serve -->
  <section class="section">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">Who We Work With</span>
        <h2 class="display-lg">Businesses With Real<br><span class="gradient-text">Customers and Real Budgets</span></h2>
        <p class="text-lg subtitle">We are built for established small and mid-sized businesses. Not pre-revenue startups, not corporations with a procurement department.</p>
      </div>

      <div class="audience-grid stagger-children">
{audiences}
      </div>
    </div>
  </section>

  <!-- Problems -->
  <section class="section" style="background: var(--bg-surface);">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">Sound Familiar?</span>
        <h2 class="display-lg">Things We Hear<br><span class="gradient-text">Almost Every Week</span></h2>
        <p class="text-lg subtitle">If two or three of these sound like your business, there is money sitting on the table and it is usually recoverable.</p>
      </div>

      <div class="problems-list stagger-children">
{problems}
      </div>
    </div>
  </section>

  <!-- Differentiators -->
  <section class="section">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">Why Us</span>
        <h2 class="display-lg">What Working With Us<br><span class="gradient-text">Is Actually Like</span></h2>
        <p class="text-lg subtitle">Six things clients tell us are different from the last agency they tried.</p>
      </div>

      <div class="diff-grid stagger-children">
{diffs}
      </div>
    </div>
  </section>

  <!-- Method -->
  <section class="section" style="background: var(--bg-surface);">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">Our Method</span>
        <h2 class="display-lg">Diagnose, Install,<br><span class="gradient-text">Then Scale</span></h2>
        <p class="text-lg subtitle">Four moves, always in that order. Skipping straight to the third is how most marketing budgets get wasted.</p>
      </div>

      <div class="methodology-phases">
{phases}
      </div>
    </div>
  </section>
"""
        + cta("Want the Honest Version",
              "of Where You Stand?",
              "Book the free call. We will tell you what is working, what is leaking, and "
              "whether you need an agency at all.",
              "Book a Free Growth Call", size="display-lg")
        + "\n  </main>\n"
        + footer()
    )


# --------------------------------------------------------------------------
# Contact
# --------------------------------------------------------------------------

def contact():
    ld = """{
    "@context": "https://schema.org",
    "@type": "ContactPage",
    "name": "Contact New Level Reach",
    "url": "%s/contact.html",
    "mainEntity": {
      "@type": "Organization",
      "name": "%s",
      "url": "%s",
      "email": "%s"
    }
  }""" % (SITE, NAME, SITE, EMAIL)

    return (
        head(
            title="Contact New Level Reach | Book a Free Growth Call",
            description="Tell us where your business is stuck and we will tell you what to fix "
                        "first. Book a free thirty-minute growth call with New Level Reach.",
            keywords="contact digital agency, free growth call, marketing consultation, "
                     "book a marketing audit",
            canonical="contact.html",
            extra_ld=[ld],
        )
        + nav()
        + f"""
  <!-- Page Header -->
  <header class="page-header">
    <div class="container reveal">
      <span class="label" style="display:inline-flex;justify-content:center;">Get In Touch</span>
      <h1 class="display-xl">Tell Us Where<br><span class="gradient-text">It's Stuck.</span></h1>
      <p class="text-lg subtitle">Pick a time below and we will spend thirty minutes on your site, your numbers and your follow-up. You will leave with a straight read on what to fix first, whether or not you work with us.</p>
    </div>
  </header>

  <main>

  <!-- Booking -->
  <section class="section" id="book" style="padding-top:0;">
    <div class="container">
      <div class="section-header reveal" style="text-align:center;">
        <span class="label" style="justify-content:center;">Book a Call</span>
        <h2 class="display-lg">Grab a Slot in<br><span class="gradient-text">the Calendar</span></h2>
        <p class="text-lg subtitle" style="margin-left:auto;margin-right:auto;">Thirty minutes, no obligation, no pitch deck. Choose whatever time suits you and you will get a confirmation straight away.</p>
      </div>

      <div class="calendar-embed reveal">
        <iframe src="{CALENDAR_URL}"
                id="nlr-booking-widget"
                title="Book a 1-to-1 strategy call with {NAME}"
                scrolling="no"
                loading="lazy"></iframe>
      </div>

      <p class="calendar-fallback text-sm">
        Calendar not loading? <a href="{CALENDAR_URL}" target="_blank" rel="noopener">Open the booking page directly</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.
      </p>
    </div>
  </section>

  <!-- Message form -->
  <section class="section" style="padding-top:0;">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">Or Write First</span>
        <h2 class="display-lg">Rather Send<br><span class="gradient-text">a Message?</span></h2>
        <p class="text-lg subtitle">Not ready to put something in the diary? Send the details instead and we will come back within one working day.</p>
      </div>

      <div class="contact-grid">

        <div class="reveal-left">
          <form id="contact-form" class="contact-form" action="{FORM_ACTION}" method="POST" novalidate>
            <div class="form-group">
              <label for="name">Your Name *</label>
              <input type="text" id="name" name="name" placeholder="Alex Morgan" required autocomplete="name">
              <span class="error-msg">Please enter your name.</span>
            </div>

            <div class="form-group">
              <label for="email">Email Address *</label>
              <input type="email" id="email" name="email" placeholder="alex@yourcompany.com" required autocomplete="email">
              <span class="error-msg">Please enter a valid email address.</span>
            </div>

            <div class="form-group">
              <label for="business">Type of Business *</label>
              <select id="business" name="business" required>
                <option value="" disabled selected>Select the closest match</option>
                <option value="trades">Trades / Contractor</option>
                <option value="clinic">Clinic / Healthcare Practice</option>
                <option value="professional">Professional Services</option>
                <option value="property">Property / Lettings</option>
                <option value="ecommerce">E-Commerce</option>
                <option value="coach">Coach / Consultant</option>
                <option value="saas">SaaS / Tech</option>
                <option value="multi-location">Multi-Location Business</option>
                <option value="other">Something Else</option>
              </select>
              <span class="error-msg">Please choose the closest match.</span>
            </div>

            <div class="form-group">
              <label for="budget">Monthly Marketing Budget</label>
              <select id="budget" name="budget">
                <option value="" disabled selected>Optional, but it helps us answer properly</option>
                <option value="under-2k">Under $2,000 per month</option>
                <option value="2k-5k">$2,000 to $5,000 per month</option>
                <option value="5k-10k">$5,000 to $10,000 per month</option>
                <option value="10k-25k">$10,000 to $25,000 per month</option>
                <option value="25k-plus">$25,000+ per month</option>
                <option value="unsure">Not sure yet</option>
              </select>
            </div>

            <div class="form-group">
              <label for="message">What's Going On? *</label>
              <textarea id="message" name="message" placeholder="Where do you think it's breaking down? What have you already tried? What would a good outcome look like six months from now?" required></textarea>
              <span class="error-msg">A sentence or two is plenty.</span>
            </div>

            <button type="submit" class="btn btn-primary" style="align-self:flex-start;">Send Message <span class="arrow">&rarr;</span></button>
          </form>

          <div class="form-success">
            <div class="check">&#10003;</div>
            <h3 class="display-md" style="margin-bottom:12px;">Got It.</h3>
            <p class="text-md text-secondary">Thanks for the detail. We will read it properly and come back within one working day with our honest read and a suggested next step.</p>
          </div>
        </div>

        <div class="contact-info reveal-right">
          <div class="contact-info-item">
            <div class="info-icon">&#9993;</div>
            <div>
              <h4>Email</h4>
              <p><a href="mailto:{EMAIL}" style="color:var(--text-secondary);">{EMAIL}</a></p>
            </div>
          </div>

          <div class="contact-info-item">
            <div class="info-icon">&#9200;</div>
            <div>
              <h4>Response Time</h4>
              <p>Within one working day, every time. We practise what we sell about follow-up speed.</p>
            </div>
          </div>

          <div class="next-steps">
            <h3 class="display-md" style="margin-bottom:8px;">What Happens Next</h3>
            <p class="text-sm text-secondary" style="margin-bottom:16px;">Three steps, no obligation at any point.</p>

            <div class="next-step">
              <div class="step-num">1</div>
              <div>
                <h4>The Growth Call</h4>
                <p>Thirty minutes at the time you picked. We ask about the business, look at your site and numbers with you, and point at what is leaking. You can act on it yourself if you want to.</p>
              </div>
            </div>

            <div class="next-step">
              <div class="step-num">2</div>
              <div>
                <h4>A Plan With Prices</h4>
                <p>If it makes sense to work together, you get a scoped plan: what we would build, in what order, what it costs, and what we expect it to move.</p>
              </div>
            </div>

            <div class="next-step">
              <div class="step-num">3</div>
              <div>
                <h4>First Build Live</h4>
                <p>Once you say go, onboarding takes a few days and the first piece is live inside two weeks. You see movement before the first invoice cycle is out.</p>
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  </section>

  </main>

  <!-- Resizes the LeadConnector booking iframe to fit its content -->
  <script src="{CALENDAR_EMBED_JS}"></script>
"""
        + footer()
    )


# --------------------------------------------------------------------------
# Blog index
# --------------------------------------------------------------------------

def blog_index():
    cards = []
    for p in POSTS:
        cards.append(f"""        <a href="blog/{p['slug']}.html" class="blog-card">
          <div class="blog-card-thumb">
            <img src="assets/blog/{p['slug']}.webp" alt="{p['thumb_alt']}" width="1600" height="900" loading="lazy" decoding="async">
          </div>
          <div class="blog-card-body">
            <div class="blog-card-meta">
              <span class="blog-category">{p['category']}</span>
              <span class="blog-date">{p['date_short']}</span>
            </div>
            <h3>{p['title']}</h3>
            <p class="blog-excerpt">{p['excerpt']}</p>
            <span class="blog-read-more">Read Article <span class="arrow">&rarr;</span></span>
          </div>
        </a>""")

    ld = """{
    "@context": "https://schema.org",
    "@type": "Blog",
    "name": "The New Level Reach Blog",
    "url": "%s/blog.html",
    "description": "Plain-spoken guides on websites, search, paid media, automation and AI for small and mid-sized businesses",
    "publisher": {
      "@type": "Organization",
      "name": "%s",
      "url": "%s"
    }
  }""" % (SITE, NAME, SITE)

    return (
        head(
            title="Blog | Practical Growth Guides | New Level Reach",
            description="Plain-spoken guides on websites, SEO, paid advertising, email, CRM, "
                        "automation and AI for small and mid-sized businesses. No jargon, no hype.",
            keywords="digital marketing blog, small business marketing guides, SEO tips, "
                     "paid ads advice, marketing automation guides",
            canonical="blog.html",
            extra_ld=[ld],
        )
        + nav()
        + f"""
  <!-- Page Header -->
  <header class="page-header">
    <div class="container reveal">
      <span class="label" style="display:inline-flex;justify-content:center;">The Blog</span>
      <h1 class="display-xl">Things Worth<br><span class="gradient-text">Knowing.</span></h1>
      <p class="text-lg subtitle">Practical writing on the parts of digital growth that actually move numbers. Written for owners and managers, not for other marketers.</p>
    </div>
  </header>

  <main>

  <section class="section" style="padding-top: 0;">
    <div class="container">
      <div class="blog-grid stagger-children">

{chr(10).join(cards)}

      </div>
    </div>
  </section>
"""
        + cta("Rather Skip Ahead",
              "to Your Own Numbers?",
              "The articles are useful. A thirty-minute look at your actual setup is more useful. "
              "That part is free.",
              "Book a Free Growth Call", size="display-lg")
        + "\n  </main>\n"
        + footer()
    )
