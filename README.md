# Sussex Cheese Rolling Society — website

The public website for a new Sussex Cheese Rolling Society: a founding-season
site for a proper cheese roll at Devil’s Dyke, near Brighton.

**Status:** founding stage. No date, permission, insurance or entries exist yet.
The site says so plainly.

**Live site:** https://jungleberi.github.io/sussex-cheese-rolling/

## What is here

A hand-written static site with no build step, no framework and no tracking.
Six pages plus a 404:

```
index.html               Home — the idea, status, plan, founder, CTA
the-roll/index.html      Proposed format, rules, cheese-wheel comparison, safety, FAQ
the-society/index.html   Story, founder, committee, charter, membership
visit/index.html         Devil’s Dyke, travel, access, respect the Downs
register/index.html      Register interest, volunteer, committee
sources/index.html       Sources, image credits, privacy, small print
404.html                 Not found
assets/css/styles.css    Shared design system
assets/js/site.js        Nav and mailto form (progressive enhancement)
assets/img/              Photography and illustrations
scripts/check_site.py    Link, asset, metadata and accessibility checks
scripts/trim-image.ps1   Crops white generation margins and compresses images
scripts/make-og.ps1      Builds the 1200×630 social card
```

## Preview locally

The site uses root-relative URLs so it behaves exactly like the GitHub Pages
project site. Serve from the **parent** directory:

```powershell
cd ..
python -m http.server 8000
```

Then open <http://localhost:8000/sussex-cheese-rolling/>.

Do not open the HTML files directly with `file://`; the root-relative asset
paths will not resolve.

## Check before deploying

```powershell
python scripts/check_site.py
```

The checker verifies every page has a title, meta description, canonical URL,
one `h1`, a skip link, image dimensions and alt text, a footer disclaimer, and
that every local link and anchor resolves. It also checks the sitemap and
required root files.

## Editing

- Copy is in the HTML. Keep the founding status, provisional date and
  “permission required” language unless the facts change.
- Do not add a confirmed event date, landowner permission, charity status,
  sponsor or committee member without evidence.
- The design tokens live at the top of `assets/css/styles.css`.
- Add new pages as `<folder>/index.html` and add them to `sitemap.xml`.
- Update the canonical URL, Open Graph tags and nav on every new page.

## The register inbox

The register form currently has no live email address:

```html
<form ... data-society-email="" ...>
```

Until an address is added, the email submit button is disabled and the page
points people to the public GitHub issue template
(`.github/ISSUE_TEMPLATE/register-interest.yml`). The form itself never posts
to a server; it composes a `mailto:` draft.

To go live, set the attribute to the society’s address and update the copy on
`register/index.html`:

```html
data-society-email="hello@example.org"
```

Then remove the “inbox is being set up” notice and test the form. Do not use an
address the society does not control.

## Imagery

The original photograph of Graham Davis was supplied by the society. The action
images, founder portrait, Devil’s Dyke landscape and cheese still life are
AI-assisted illustrations created from that photograph and text prompts. They
are illustrative, not documentary, and are credited as such on the site and in
`the-society/index.html`.

The PNG originals were cropped and compressed with `scripts/trim-image.ps1`;
the JPEGs in `assets/img/` are the web assets.

## Deployment

GitHub Pages is deployed by GitHub Actions from
[`.github/workflows/pages.yml`](.github/workflows/pages.yml). On every push to
`main`, the workflow stages the public files into `_site` and deploys them with
`actions/deploy-pages`. The artifact deliberately excludes `docs/`, `scripts/`
and `.github/`.

The repository started on the legacy branch build. It was switched to Actions
because the legacy build intermittently served 0-byte directory pages during
deploys; the Actions artifact is uploaded and deployed atomically.

For a fresh setup:

```powershell
gh api -X PUT repos/jungleberi/sussex-cheese-rolling/pages -f build_type=workflow
git push origin main
```

Or set **Settings → Pages → Source** to **GitHub Actions**.

Then check:

- <https://jungleberi.github.io/sussex-cheese-rolling/>
- every subpage (`/the-roll/`, `/the-society/`, `/visit/`, `/register/`, `/sources/`)
- assets load with the `/sussex-cheese-rolling/` prefix
- the 404 page works

## Sources

- BBC News, “German YouTuber retains cheese roll champion title”, 25 May 2026.
- BBC News, “Hundreds gather to roll eggs down Devil’s Dyke”, 6 April 2026.
- National Trust, Devil’s Dyke visitor and history pages.
- Wikipedia, “Cooper’s Hill Cheese-Rolling and Wake”.
- Brighton & Hove Buses, route 77.

Full links and notes are on the live `sources/` page.

## Legal and safety guardrails

The site states that the society is an unincorporated association in formation,
not a charity, and is not affiliated with the National Trust, the South Downs
National Park Authority or any other cheese-rolling event. No event is
confirmed, no permission is implied, and nothing on the site is advice to roll
a cheese down a hill.

Do not weaken those statements without the committee’s agreement and evidence.

## Licence

Site code: MIT. Society name, copy, supplied photograph and generated images:
© 2026 Sussex Cheese Rolling Society. See `LICENSE`.
