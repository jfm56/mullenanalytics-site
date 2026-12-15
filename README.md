# mullenanalytics.com

The company website for Mullen Analytics & AI Consulting LLC. It presents the
firm's consulting capabilities. The ESiQ platform lives in a separate repository.

## Preview on your computer

Double-click `index.html`. No install is needed.

## Edit a page

1. Edit the page body in `src/pages/` (one file per page).
2. Shared header, footer, phone, email and scheduling link are in `build.py`.
3. Run `python build.py` to rebuild the pages in the project root.
4. Styles are in `css/site.css`.

## Publish

The project root is a plain static site. Any static host can serve it as is
(Vercel: framework preset "Other", no build command, output directory `.`).

## Pages

| File | Purpose |
| --- | --- |
| index.html | Home |
| services.html | Services and deliverables |
| work.html | Project summaries |
| about.html | Founder and working principles |
| government.html | Registration details and NAICS codes |
| contact.html | Contact details |
