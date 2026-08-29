"""Renders an individual blog article page."""

from chrome import SITE, NAME, head, nav, footer, cta


def article(post):
    ld = """{
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    "headline": "%s",
    "description": "%s",
    "url": "%s/blog/%s.html",
    "datePublished": "%s",
    "dateModified": "%s",
    "image": "%s/assets/blog/%s.jpg",
    "articleSection": "%s",
    "author": {"@type": "Organization", "name": "%s"},
    "publisher": {
      "@type": "Organization",
      "name": "%s",
      "url": "%s",
      "logo": {"@type": "ImageObject", "url": "%s/assets/logo.png"}
    },
    "mainEntityOfPage": {"@type": "WebPage", "@id": "%s/blog/%s.html"}
  }""" % (
        post["title"], post["description"], SITE, post["slug"],
        post["date_iso"], post["date_iso"], SITE, post["slug"],
        post["category"].replace("&amp;", "&"), NAME, NAME, SITE, SITE, SITE, post["slug"],
    )

    crumb_ld = """{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {"@type": "ListItem", "position": 1, "name": "Home", "item": "%s/"},
      {"@type": "ListItem", "position": 2, "name": "Blog", "item": "%s/blog.html"},
      {"@type": "ListItem", "position": 3, "name": "%s"}
    ]
  }""" % (SITE, SITE, post["breadcrumb"])

    return (
        head(
            title=f"{post.get('seo_title') or post['title']} | {NAME}",
            description=post["description"],
            keywords=post["keywords"],
            canonical=f"blog/{post['slug']}.html",
            depth=1,
            extra_ld=[ld, crumb_ld],
            og_type="article",
            og_image=f"assets/blog/{post['slug']}.jpg",
        )
        + nav(depth=1)
        + f"""
  <!-- Article -->
  <article class="blog-article">
    <div class="container">
      <div class="blog-article-header reveal">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">Home</a>
          <span class="sep">/</span>
          <a href="../blog.html">Blog</a>
          <span class="sep">/</span>
          <span>{post['breadcrumb']}</span>
        </nav>
        <span class="blog-category">{post['category']}</span>
        <h1>{post['title']}</h1>
        <div class="blog-article-meta">
          <span>{NAME}</span>
          <span class="meta-divider"></span>
          <span>{post['date_long']}</span>
          <span class="meta-divider"></span>
          <span>{post['read_time']}</span>
        </div>
      </div>

      <figure class="blog-hero-image reveal">
        <img src="../assets/blog/{post['slug']}.webp" alt="{post['thumb_alt']}" width="1600" height="900" fetchpriority="high" decoding="async">
      </figure>

      <div class="blog-content reveal">
{post['body'].strip()}
      </div>
    </div>
  </article>
"""
        + cta("Want This Looked At",
              "On Your Own Setup?",
              "Book a free thirty-minute growth call. We will go through your site, your numbers "
              "and your follow-up, and tell you what to fix first.",
              "Book a Free Growth Call", depth=1, size="display-lg")
        + footer(depth=1)
    )
