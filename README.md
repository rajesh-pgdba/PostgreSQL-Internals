# My notes site

One website with a sidebar. Every HTML file in `pages/` becomes a tab on the left.
GitHub builds and publishes the site automatically every time you push.

```
config.json                   site name, accent colour, and which page opens first
index.html                    the site: sidebar + page viewer (no need to edit)
pages/                        put your HTML files here
  00-welcome.html             -> tab "Welcome"
  postgres/                   -> group "Postgres" in the sidebar
    01-logical-replication-views.html
    02-wal-status.html
scripts/build_index.py        makes pages.json (the tab list); the workflow runs it for you
.github/workflows/deploy.yml  builds and publishes to GitHub Pages on every push to main
```

## One-time setup

1. On github.com, create a new repository (for example `notes`). Public is free;
   a private repository needs a paid plan for Pages, and the published site is still public.
2. Upload these files to it (keep the folder structure), or push them with git:
   ```bash
   cd site
   git init -b main
   git add .
   git commit -m "Starter site"
   git remote add origin https://github.com/<your-user>/<repo>.git
   git push -u origin main
   ```
3. In the repository: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. Open the **Actions** tab. If the first "Deploy site" run failed because Pages wasn't enabled yet,
   click it and choose **Re-run jobs**.
5. Your site is at `https://<your-user>.github.io/<repo>/`.

## Customize

Edit `config.json`:

```json
{
  "title": "DBA notes",
  "accentColor": "#0f766e",
  "homePage": "00-welcome"
}
```
`homePage` is the file path inside `pages/` without `.html`, for example `postgres/02-wal-status`.

## Adding a page

Drop an `.html` file into `pages/` (or a subfolder to group it), then commit and push,
or use **Add file → Upload files** on github.com. The tab appears about a minute later.

- Tab name = the page's `<title>`; without one, the file name is used.
- Order = file name; use `01-`, `02-` prefixes (the number isn't shown).
- Names starting with `_` are skipped, which is useful for drafts and shared assets.
- Each tab has its own link, e.g. `https://<your-user>.github.io/<repo>/#/postgres/02-wal-status`.

## Preview on your own computer

```bash
python3 scripts/build_index.py
python3 -m http.server 8000
```
Then open http://localhost:8000. Double-clicking `index.html` does not work, because the browser
blocks reading `pages.json` from a file.

## Keep in mind

The site is public on the internet. Don't put passwords, internal hostnames, IP addresses
or customer details in the pages.
