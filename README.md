# New Level Reach — Website

A static marketing site for New Level Reach: 30 pages, no build dependencies, no
JavaScript framework. Deploy the `site/` folder to any static host.

## Layout

```
site/                     ← the deployable website
  index.html              home
  services.html           services index
  about.html  contact.html  blog.html
  services/*.html         13 service detail pages
  blog/*.html             12 articles
  css/styles.css          the whole design system
  js/main.js              particles, scroll reveal, counters, FAQ, nav, form
  assets/                 logos, favicons, social share image
  assets/blog/            article photos (CC0) + CREDITS.json
  sitemap.xml  robots.txt

build/                    ← the generator that produces site/*.html
  build.py                regenerates every page
  qa.py                   link / metadata / schema / external-URL sweep
  fetch_blog_images.py    re-fetches the CC0 article photos
logo.jpeg                 original supplied logo
```

## Editing content

The HTML in `site/` is generated. Edit the source in `build/`, then run:

```bash
python3 build/build.py
```

That rewrites every HTML page plus `sitemap.xml` and `robots.txt`. It does **not**
touch `css/`, `js/` or `assets/` — those are hand-maintained, so edit them directly.

| To change | Edit |
| --- | --- |
| Domain, email, form endpoint, nav, footer, service list | `build/chrome.py` |
| Home / services / about / contact / blog index copy | `build/pages_core.py` |
| Any service page's copy or FAQs | `build/content_services.py` |
| Blog articles | `build/content_blog.py` |
| Page structure or markup | `build/pages_*.py` |
| Colours, type, spacing, components | `site/css/styles.css` |

If you would rather stop using the generator, just delete `build/` and edit the
HTML in `site/` by hand. Nothing in `site/` depends on it at runtime.

## Before going live

1. **Domain.** Currently `https://newlevelreach.com`, set in `build/chrome.py` as
   `SITE`. It appears in canonical tags, Open Graph URLs, JSON-LD and the sitemap.
   Change it there and rebuild.
2. **Email.** `hello@newlevelreach.com`, also in `build/chrome.py` (`EMAIL`).
   It also appears once in `site/js/main.js` in the form-error fallback message.
3. **Contact form.** `FORM_ACTION` in `build/chrome.py` points at
   `https://formspree.io/f/YOUR_FORM_ID`. Create a Formspree form (or swap in any
   endpoint that accepts a POST and returns JSON) and replace the ID, or the form
   will fail on submit. The booking calendar works independently of this.
4. **Social links.** The three footer icons are `href="#"` placeholders.
5. **Statistics.** The homepage figures — 2.8x median lead growth, 92% retention,
   140+ projects, 30 days to first result — are placeholders. Replace them with
   real numbers or remove the blocks before publishing.

## Booking calendar

Every primary call-to-action on the site — 103 buttons across nav, hero sections,
the CTA band on all 30 pages, and the footer — links straight to the booking
calendar and opens it in a new tab. The widget is *also* embedded on
`contact.html` under the `#book` anchor for anyone who arrives via the Contact
nav item, with the message form kept below it as an alternative.

Both the widget URL and the resizer script are set in `build/chrome.py`:

```python
CALENDAR_URL      = "https://api.leadconnectorhq.com/widget/bookings/1-to-1-strategy-call-"
CALENDAR_EMBED_JS = "https://link.msgsndr.com/js/form_embed.js"
BOOK_HREF         = "contact.html#book"
```

Change the calendar in GoHighLevel and only `CALENDAR_URL` needs updating here.
There is a text fallback under the embed linking straight to the booking page in
case the iframe is blocked.

## Brand

| | |
| --- | --- |
| Accent | `#FA4E04` (sampled from the logo) |
| Accent bright | `#FF6A2B` |
| Accent soft | `#FFC46B` |
| Background | `#0A0A0C` → `#121216` → `#1C1C22` |
| Display type | Space Grotesk |
| Body type | Inter |

Logo assets were derived from `logo.jpeg` by knocking out the white background and
recolouring the charcoal letterforms to `#F2F2F6` so they read on the dark theme.
`logo-dark.*` and `logo-mark-dark.*` keep the original charcoal for light contexts.

## Content framework

The site is organised around the **Reach Ladder** — four levels a business climbs,
with each of the 13 services assigned to one:

1. **Presence** — web design
2. **Discovery** — SEO, paid advertising, social media
3. **Response** — email automation, workflow automation, CRM, conversational AI,
   voice AI, integrations, GoHighLevel, virtual assistants
4. **Recognition** — branding

The working method is three moves: **Diagnose → Install → Scale**.

The homepage deliberately mirrors the reference site's layout section for section (hero + badges → principles marquee → four-card grid → three-step timeline → stats counters → CTA band). All copy is original.

## Blog photography

Each article has a cover photo used both as its blog-index thumbnail and its
in-article hero, and as the `og:image` when the post is shared.

Every image is **CC0 or Public Domain Mark**, sourced through Openverse, so none
carries an attribution requirement. Provenance is recorded anyway in
`site/assets/blog/CREDITS.json`. To swap or re-fetch them, edit the per-post
search terms at the top of `build/fetch_blog_images.py` and run it; alt text
lives with each post in `build/content_blog.py` as `thumb_alt`.

## Checking the site

```bash
python3 build/qa.py
```

Crawls every page and reports broken internal links, dead anchors, missing
images, unlabelled images or buttons, duplicate or over-long titles and
descriptions, invalid JSON-LD, unrendered template placeholders, and any
external URL that does not return 200.

## Preview locally

```bash
python3 -m http.server 8000 --directory site
```

Then open <http://localhost:8000>.
