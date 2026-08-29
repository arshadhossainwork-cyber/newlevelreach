"""Shared page chrome for the New Level Reach site.

Every page is assembled from the same head / nav / footer so the 30-odd
HTML files stay in sync. Run build/build.py to regenerate site/.
"""

SITE = "https://newlevelreach.com"
NAME = "New Level Reach"
EMAIL = "hello@newlevelreach.com"
FOOTER_BLURB = (
    "Practical digital infrastructure for small and mid-sized businesses "
    "that want their marketing to pay for itself."
)
FOOTER_SIGNOFF = "Built to reach further."
COPYRIGHT_YEAR = "2026"

# Formspree endpoint for the contact form. Replace the ID below with the one
# from your own Formspree account before going live.
FORM_ACTION = "https://formspree.io/f/YOUR_FORM_ID"

# GoHighLevel / LeadConnector booking widget. Embedded on contact.html; every
# "book a call" button on the site points at that embed (contact.html#book).
CALENDAR_URL = "https://api.leadconnectorhq.com/widget/bookings/1-to-1-strategy-call-"
CALENDAR_EMBED_JS = "https://link.msgsndr.com/js/form_embed.js"
BOOK_HREF = CALENDAR_URL          # every "book a call" button links straight here

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Inter:wght@300;400;500;600;700"
    "&family=Space+Grotesk:wght@400;500;600;700&display=swap"
)

# (slug, short nav label, full service name, ladder level)
SERVICES = [
    ("web-design",          "Web Design",         "Web Design &amp; Development",        1),
    ("seo",                 "SEO",                "SEO Services",                        2),
    ("paid-advertising",    "Paid Ads",           "Paid Advertising",                    2),
    ("social-media",        "Social Media",       "Social Media Marketing",              2),
    ("email-automation",    "Email Marketing",    "Email Marketing &amp; Automation",    3),
    ("automations-workflow","Automations",        "Automations &amp; Workflow",          3),
    ("crm-sales-pipeline",  "CRM &amp; Pipeline", "CRM &amp; Sales Pipeline",            3),
    ("conversational-ai",   "Conversational AI",  "Conversational AI &amp; Chatbots",    3),
    ("voice-ai",            "Voice AI",           "Voice AI",                            3),
    ("integrations",        "Integrations",       "Integrations &amp; Plugins",          3),
    ("go-high-level",       "GoHighLevel",        "GoHighLevel Setup &amp; Management",  3),
    ("virtual-assistants",  "Virtual Assistants", "Virtual Assistants",                  3),
    ("branding",            "Branding",           "Branding &amp; Creative",             4),
]

LADDER = {
    1: ("Presence",    "The ground you stand on"),
    2: ("Discovery",   "Getting found by people already looking"),
    3: ("Response",    "What happens in the minutes after someone raises a hand"),
    4: ("Recognition", "Being the one they remember and choose"),
}


def _p(depth):
    """Relative prefix to the site root."""
    return "../" * depth


def head(title, description, keywords, canonical, depth=0, extra_ld=(), og_type="website",
         og_image="assets/og-image.png"):
    p = _p(depth)
    ld_blocks = "\n".join(
        '  <script type="application/ld+json">\n  %s\n  </script>' % b.strip()
        for b in extra_ld
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="keywords" content="{keywords}">
  <link rel="canonical" href="{SITE}/{canonical}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{SITE}/{canonical}">
  <meta property="og:image" content="{SITE}/{og_image}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{p}assets/favicon.ico" sizes="any">
  <link rel="icon" href="{p}assets/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="{p}assets/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="{p}css/styles.css">
{ld_blocks}
</head>
<body>

  <canvas id="canvas-bg"></canvas>
"""


def nav(depth=0):
    p = _p(depth)
    return f"""
  <!-- Navigation -->
  <nav class="nav" role="navigation" aria-label="Main navigation">
    <div class="container">
      <a href="{p}index.html" class="nav-logo" aria-label="{NAME} home">
        <img src="{p}assets/logo-mark.webp" alt="{NAME} logo" width="97" height="36">
        <span class="nav-logo-text">New Level Reach</span>
      </a>
      <div class="nav-links">
        <a href="{p}index.html">Home</a>
        <a href="{p}services.html">Services</a>
        <a href="{p}blog.html">Blog</a>
        <a href="{p}about.html">About</a>
        <a href="{p}contact.html">Contact</a>
        <a href="{BOOK_HREF}" class="btn btn-primary btn-sm nav-cta desktop-only" target="_blank" rel="noopener">Book a Call <span class="arrow">&rarr;</span></a>
      </div>
      <button class="menu-toggle" aria-label="Toggle menu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </nav>

  <div class="mobile-menu" role="navigation" aria-label="Mobile navigation">
    <a href="{p}index.html">Home</a>
    <a href="{p}services.html">Services</a>
    <a href="{p}blog.html">Blog</a>
    <a href="{p}about.html">About</a>
    <a href="{p}contact.html">Contact</a>
    <a href="{BOOK_HREF}" class="btn btn-primary" style="margin-top:16px" target="_blank" rel="noopener">Book a Call</a>
  </div>
"""


def footer(depth=0):
    p = _p(depth)
    links = "\n".join(
        f'          <a href="{p}services/{slug}.html">{label}</a>'
        for slug, label, _full, _lvl in SERVICES
    )
    return f"""
  <!-- Footer -->
  <footer class="footer" role="contentinfo">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="footer-logo">
            <img src="{p}assets/logo-mark.webp" alt="{NAME} logo" width="86" height="32">
            <span class="footer-logo-text">New Level Reach</span>
          </div>
          <p>{FOOTER_BLURB}</p>
          <div class="footer-social">
            <a href="#" aria-label="LinkedIn">in</a>
            <a href="#" aria-label="Instagram">ig</a>
            <a href="#" aria-label="X">x</a>
          </div>
        </div>
        <div class="footer-col">
          <h4>Pages</h4>
          <a href="{p}index.html">Home</a>
          <a href="{p}services.html">Services</a>
          <a href="{p}blog.html">Blog</a>
          <a href="{p}about.html">About</a>
          <a href="{p}contact.html">Contact</a>
        </div>
        <div class="footer-col">
          <h4>Services</h4>
{links}
        </div>
        <div class="footer-col">
          <h4>Contact</h4>
          <a href="{BOOK_HREF}" target="_blank" rel="noopener">Book a call</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; {COPYRIGHT_YEAR} {NAME}. All rights reserved.</span>
        <span>{FOOTER_SIGNOFF}</span>
      </div>
    </div>
  </footer>

  <script src="{_p(depth)}js/main.js"></script>
</body>
</html>
"""


def cta(heading_a, heading_b, body, button, depth=0, size="display-xl"):
    """The recurring closing call-to-action band."""
    return f"""
  <!-- CTA -->
  <section class="section cta-section">
    <div class="container reveal">
      <h2 class="{size}">{heading_a}<br><span class="gradient-text">{heading_b}</span></h2>
      <p class="text-lg">{body}</p>
      <a href="{BOOK_HREF}" class="btn btn-primary" target="_blank" rel="noopener">{button} <span class="arrow">&rarr;</span></a>
    </div>
  </section>
"""


ORG_LD = """{
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "%s",
    "url": "%s",
    "logo": "%s/assets/logo.png",
    "image": "%s/assets/og-image.png",
    "description": "Digital growth partner for small and mid-sized businesses. Websites, SEO, paid media, automation, AI and CRM installed as one connected setup.",
    "email": "%s",
    "sameAs": []
  }""" % (NAME, SITE, SITE, SITE, EMAIL)
