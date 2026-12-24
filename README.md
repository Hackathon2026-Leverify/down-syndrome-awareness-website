# Down syndrome awareness website

A website for parents, in English and Urdu. It is plain HTML, CSS and a little JavaScript, with no server or database.

**Status: draft, not launched yet.** Every page carries a draft banner and asks search engines not to list it. Read [GUIDELINES.md](GUIDELINES.md) before changing any content.

## Project structure

| Path | What it is |
|---|---|
| `site/` | The finished website, and the only folder Netlify publishes. **Do not edit by hand**, because the next build replaces it. |
| `site/ur/` | The Urdu pages (right to left) |
| `src/` | Where all changes are made |
| `netlify.toml` | Netlify settings: publish folder and security headers |
| `GUIDELINES.md` | Accuracy and privacy rules. Not published. |

| File in `src/` | What it holds |
|---|---|
| `build.py`, `base.py` | Homepage, menu, video list and the shorter pages |
| `content.py` | Myths and At home activities |
| `stories.py` | Mom's and Dad's story |
| `guide.html` | English text of the longer pages (New parents has both languages) |
| `urdu.txt`, `keys.json` | Urdu for the longer pages. Line `n` in `urdu.txt` translates item `n` in `keys.json`. |
| `guide.py` | Lays out the longer pages |
| `output.py` | Page titles, descriptions and addresses, site name, draft setting |
| `site.css`, `site.js` | Design and behaviour |
| `photos/`, `fonts/` | Images and fonts |

## Run it on your computer

You need Python 3.12 or newer.

```bash
pip install beautifulsoup4
```

```bash
python3 src/build.py
```

```bash
python3 -m http.server 8000 --directory site
```

Then open http://localhost:8000. Opening the files directly will not work, because links start with `/`. The build also writes `preview.html`, the whole site in one file, which opens with a double click.

## Change text

1. Edit the file in `src/`, in **both** languages.
2. If you change an English line in `guide.html`, make the same change in `keys.json`. The build stops with an error if they do not match.
3. Run the build, check the pages, then commit `src/` **and** `site/` together.

## Change images and videos

- **Photo:** replace `src/photos/front-page-cutout.webp`, keeping the name. Remove location data first, and only use photos the family has approved.
- **Video:** in `src/build.py`, find `class="vid"`. Put the 11-character YouTube id in `data-yt`, and remove `disabled` and the "Coming soon" line. Videos load from youtube-nocookie.com, and only after a click.

## Publish updates

Netlify watches the `main` branch. Once the repository is connected, every push to `main` updates the website automatically.

```bash
git add -A
```

```bash
git commit -m "Describe the change"
```

```bash
git push origin main
```

Netlify runs no build. It publishes `site/` as it is in the repository, so always build before you commit.

## Netlify settings

First connection: **Add new project > Import an existing project > GitHub**, choose this repository, branch `main`. Leave the build command empty; the publish directory is `site` (already set in `netlify.toml`). Netlify provides HTTPS on its free `netlify.app` address.

- **Undo a bad update:** open **Deploys** in Netlify, choose an earlier one and publish it again.
- **Security headers:** `netlify.toml`. A new outside service is blocked until it is added to `Content-Security-Policy` there.
- Never put passwords, keys or tokens in this repository.

## Public launch

In `src/output.py`:

1. Set `SITE_NAME`, and `SITE_URL` to the address, for example `https://example.netlify.app` with no slash at the end. This adds language and canonical links.
2. Set `DRAFT=False`. This removes the banner, lets search engines list the site, and adds a sitemap.
3. Build, commit and push.

The family approved their story and photo, and the Urdu was checked, on 24 December 2026. Before launch, the "Add yours" form must be connected or removed. It sends nothing at present.

## Never add

This repository is public, so anything pushed here can be seen and copied by anyone.

Medical records, reports, consent forms, the family's names or older drafts.
