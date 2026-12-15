"""Builds the static site.

Each file in src/pages/ holds one page body. The first lines carry its settings:
    title: ...        (browser tab title)
    description: ...  (search-engine description)
    nav: ...          (which menu item to mark as current)
A line of three dashes ends the settings. This script wraps each body in the
shared header and footer and writes the finished page to the project root.

Run:  python build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
PAGES = ROOT / "src" / "pages"

COMPANY = "Mullen Analytics & AI Consulting LLC"
PHONE = "732-998-3997"
EMAIL = "jmullen@mullenanalytics.com"
SCHEDULE = "https://calendar.app.google/4JuyKX7s75GmJT5u9"

NAV = [
    ("services.html", "Services", "services"),
    ("work.html", "Work", "work"),
    ("about.html", "About", "about"),
    ("government.html", "Government buyers", "government"),
]

LAYOUT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Company website for a small data analytics and AI consulting firm serving emergency services and local government. Pages cover services, completed work, the founder, facts for government buyers, and contact details. Navy and white consulting site.">
<meta name="description" content="{description}">
<link rel="icon" href="assets/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32x32.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=Public+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">
      <img src="assets/navbar-logo.png" alt="" width="44" height="35">
      <span class="brand-name">Mullen Analytics<small>&amp; AI Consulting</small></span>
    </a>
    <nav class="nav" aria-label="Main">
{nav}
      <a class="btn" href="contact.html">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <h2>{company}</h2>
        <p>Data analytics and AI consulting for emergency services and local government. Veteran-owned. Tabernacle, New Jersey.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="mailto:{email}">{email}</a></li>
          <li><a href="tel:+1{phone_digits}">{phone}</a></li>
          <li><a href="{schedule}">Schedule a call</a></li>
          <li><a href="https://www.linkedin.com/company/mullen-analytics">LinkedIn</a></li>
        </ul>
      </div>
      <div>
        <h2>Site</h2>
        <ul>
          <li><a href="services.html">Services</a></li>
          <li><a href="work.html">Work</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="government.html">Government buyers</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="https://esiq1.com">ESiQ platform</a></li>
        </ul>
      </div>
      <div>
        <h2>Registration</h2>
        <ul>
          <li>UEI XTHGJ49ENBL8</li>
          <li>CAGE 16ZA5</li>
        </ul>
      </div>
    </div>
    <p class="legal">&copy; 2026 {company}. Please do not send patient information through this site or by email.</p>
  </div>
</footer>
</body>
</html>
"""


def build():
    for src in sorted(PAGES.glob("*.html")):
        head, body = src.read_text(encoding="utf-8").split("\n---\n", 1)
        meta = dict(line.split(": ", 1) for line in head.strip().splitlines())
        nav = "\n".join(
            '      <a href="{0}"{2}>{1}</a>'.format(
                href, label, ' aria-current="page"' if key == meta.get("nav") else ""
            )
            for href, label, key in NAV
        )
        page = LAYOUT.format(
            title=meta["title"],
            description=meta["description"],
            nav=nav,
            body=body.strip(),
            company=COMPANY.replace("&", "&amp;"),
            email=EMAIL,
            phone=PHONE,
            phone_digits=PHONE.replace("-", ""),
            schedule=SCHEDULE,
        )
        (ROOT / src.name).write_text(page, encoding="utf-8")
        print("built", src.name)


if __name__ == "__main__":
    build()
