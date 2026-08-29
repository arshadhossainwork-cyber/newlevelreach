"""Renders an individual service detail page."""

import json

from chrome import SITE, NAME, LADDER, BOOK_HREF, head, nav, footer, cta


def _esc_json(s):
    """Strip HTML entities that would be wrong inside a JSON-LD string."""
    return (s.replace("&amp;", "&").replace("&mdash;", "—")
             .replace("&rsquo;", "’").replace("&ldquo;", '"').replace("&rdquo;", '"')
             .replace("&pound;", "£").replace("&nbsp;", " "))


def service(s):
    level_name, level_line = LADDER[s["level"]]

    service_ld = """{
    "@context": "https://schema.org",
    "@type": "Service",
    "name": "%s",
    "serviceType": "%s",
    "url": "%s/services/%s.html",
    "description": "%s",
    "provider": {"@type": "Organization", "name": "%s", "url": "%s"}
  }""" % (
        _esc_json(s["name"]), _esc_json(s["name"]), SITE, s["slug"],
        _esc_json(s["meta_desc"]), NAME, SITE,
    )

    faq_items = ",\n".join(
        '      {"@type": "Question", "name": %s, "acceptedAnswer": {"@type": "Answer", "text": %s}}'
        % (json.dumps(_esc_json(q)), json.dumps(_esc_json(a)))
        for q, a in s["faqs"]
    )
    faq_ld = """{
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
%s
    ]
  }""" % faq_items

    crumb_ld = """{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {"@type": "ListItem", "position": 1, "name": "Home", "item": "%s/"},
      {"@type": "ListItem", "position": 2, "name": "Services", "item": "%s/services.html"},
      {"@type": "ListItem", "position": 3, "name": %s}
    ]
  }""" % (SITE, SITE, json.dumps(_esc_json(s["breadcrumb"])))

    includes = "\n".join(
        f"""        <div class="include-item">
          <div class="check-icon">&#10003;</div>
          <div>
            <h4>{title}</h4>
            <p>{body}</p>
          </div>
        </div>"""
        for title, body in s["includes"]
    )

    process = "\n".join(
        f"""        <div class="process-step">
          <div class="step-number">{i:02d}</div>
          <h3>{title}</h3>
          <p>{body}</p>
        </div>"""
        for i, (title, body) in enumerate(s["process"], 1)
    )

    results = "\n".join(
        f"""        <div class="result-card">
          <div class="result-icon">{icon}</div>
          <h4>{title}</h4>
          <p>{body}</p>
        </div>"""
        for icon, title, body in s["results"]
    )

    faqs = "\n".join(
        f"""        <div class="faq-item">
          <button class="faq-question" aria-expanded="false">
            <span>{q}</span>
            <span class="faq-toggle">+</span>
          </button>
          <div class="faq-answer">
            <div class="faq-answer-inner">
              <p>{a}</p>
            </div>
          </div>
        </div>"""
        for q, a in s["faqs"]
    )

    return (
        head(
            title=s["meta_title"],
            description=s["meta_desc"],
            keywords=s["keywords"],
            canonical=f"services/{s['slug']}.html",
            depth=1,
            extra_ld=[service_ld, faq_ld, crumb_ld],
        )
        + nav(depth=1)
        + f"""
  <!-- Service Hero -->
  <header class="service-hero">
    <div class="container">
      <div class="service-hero-content reveal">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">Home</a>
          <span class="sep">/</span>
          <a href="../services.html">Services</a>
          <span class="sep">/</span>
          <span>{s['breadcrumb']}</span>
        </nav>
        <div class="tag"><span class="dot"></span> Level {s['level']:02d} &mdash; {level_name}</div>
        <h1 class="display-xl">{s['h1'][0]}<br><span class="gradient-text">{s['h1'][1]}</span></h1>
        <p class="service-desc">{s['hero']}</p>
        <a href="{BOOK_HREF}" class="btn btn-primary" target="_blank" rel="noopener">{s['hero_cta']} <span class="arrow">&rarr;</span></a>
      </div>
    </div>
  </header>

  <main>

  <!-- What's included -->
  <section class="section">
    <div class="container">
      <div class="section-header reveal">
        <span class="label">What's Included</span>
        <h2 class="display-lg">{s['includes_h2'][0]}<br><span class="gradient-text">{s['includes_h2'][1]}</span></h2>
      </div>
      <div class="includes-grid stagger-children">
{includes}
      </div>
    </div>
  </section>

  <!-- Process -->
  <section class="section" style="background: var(--bg-surface);">
    <div class="container">
      <div class="section-header reveal" style="text-align:center;">
        <span class="label" style="justify-content:center;">How We Work</span>
        <h2 class="display-lg">{s['process_h2']}</h2>
        <p class="text-lg subtitle" style="margin-left:auto;margin-right:auto;">{s['process_sub']}</p>
      </div>
      <div class="process-steps stagger-children">
{process}
      </div>
    </div>
  </section>

  <!-- Results -->
  <section class="section">
    <div class="container">
      <div class="section-header reveal" style="text-align:center;">
        <span class="label" style="justify-content:center;">What You Get</span>
        <h2 class="display-lg">{s['results_h2'][0]}<br><span class="gradient-text">{s['results_h2'][1]}</span></h2>
      </div>
      <div class="results-grid stagger-children">
{results}
      </div>
    </div>
  </section>

  <!-- FAQ -->
  <section class="section faq-section">
    <div class="container">
      <div class="section-header reveal" style="text-align:center;">
        <span class="label" style="justify-content:center;">FAQ</span>
        <h2 class="display-lg">Questions We Get<br><span class="gradient-text">About {s['faq_topic']}</span></h2>
      </div>
      <div class="faq-list reveal">
{faqs}
      </div>
    </div>
  </section>
"""
        + cta(s["cta"][0], s["cta"][1], s["cta"][2], s["cta"][3], depth=1, size="display-lg")
        + "\n  </main>\n"
        + footer(depth=1)
    )
