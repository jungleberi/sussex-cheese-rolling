# Sussex Cheese Rolling Society Website Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (native, this session). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and publish a six-page static website for the Sussex Cheese Rolling Society that explains the founding idea, takes register-interest expressions, and looks credible enough to share with participants, landowners and sponsors.

**Architecture:** Hand-written HTML5 pages sharing one CSS file and one progressive-enhancement JS file. No build step. GitHub Pages serves the repo root from `main`. A Python standard-library checker validates links, assets and metadata before deploy.

**Tech Stack:** HTML5, CSS3 (custom properties, grid, container queries where useful), vanilla JS, Python 3 standard library for checks, GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-12-13-sussex-cheese-rolling-design.md`

## Global Constraints

- Public repo `jungleberi/sussex-cheese-rolling`, Pages at `https://jungleberi.github.io/sussex-cheese-rolling/`.
- No frameworks, no runtime dependencies, no analytics, no cookies, no server-side code.
- Founding status, provisional date, pending permission and “not affiliated” disclaimer must appear on every page.
- British English. No fake history, no invented committee members, no invented charity or sponsor.
- Images based on Graham Davis’s photo must be captioned/credited as AI-assisted illustrations, not documentary photographs.
- All pages must work without JS; the register form falls back to a mailto link.
- Accessibility: skip link, semantic landmarks, one `h1` per page, alt text, visible focus, reduced-motion support, AA contrast.
- Performance: no layout shift from images (`width`/`height` or aspect-ratio), fonts loaded with `display=swap`, images compressed.

## Review Focus

- **Register CTA with no real inbox:** must never present a broken mailto as working. The placeholder is gated behind a clearly marked config and README note.
- **Claims that could be read as confirmed:** date, venue permission, insurance, charity status. Every one must be visibly provisional or negated.
- **AI imagery mistaken for documentary:** captions and sources page must disclose it; alt text must describe what is shown without implying a real event.
- **Mobile navigation and long words:** “Devil’s Dyke”, “Gloucestershire”, “National Trust” must not overflow at 360px.
- **Missing assets on Pages:** relative paths must survive folder-style URLs (`/the-roll/`), not just root serving.

---

### Task 1: Scaffold and shared design system

**Files:**
- Create: `index.html`, `the-roll/index.html`, `the-society/index.html`, `visit/index.html`, `register/index.html`, `sources/index.html`, `404.html`
- Create: `assets/css/styles.css`, `assets/js/site.js`
- Create: `.nojekyll`, `favicon.svg`, `README.md`
- Copy: `assets/img/graham-davis.jpg`

**Interfaces:**
- Produces: CSS tokens (`--chalk`, `--paper`, `--flint`, `--cheese`, `--down`, `--line`, `--font-display`, `--font-body`, `--font-mono`), shared classes (`.site-header`, `.nav`, `.shell`, `.btn`, `.eyebrow`, `.status`, `.footer`, `.photo-frame`, `.prose`), and `data-nav` active-link logic.

- [ ] Create the directory tree and placeholder pages with shared masthead/footer markup.
- [ ] Build the CSS token layer, reset, typography, shell, header, nav, buttons, footer, photo frames, grain and contour background.
- [ ] Add the mobile nav toggle and current-page marker in `assets/js/site.js`.
- [ ] Add `.nojekyll`, favicon and README.
- [ ] Verify every placeholder page loads at `python -m http.server 8000` with no 404s.

### Task 2: Home page

**Files:**
- Modify: `index.html`
- Modify: `assets/css/styles.css` (home sections only)

**Interfaces:**
- Consumes: shared shell, tokens and classes from Task 1.
- Produces: links to `the-roll/`, `the-society/`, `visit/`, `register/`, `sources/`.

- [ ] Build the hero with “Cheese. Gravity. Sussex.”, founding badge, status panel and two CTAs.
- [ ] Add the status ticker, “A society, not a stunt” section, three-step plan, “Why the Dyke” facts, founder feature and closing CTA.
- [ ] Use `hero-action` image if generation succeeds; otherwise use the founder photo in an editorial crop.
- [ ] Verify at 360px, 768px and 1440px: no overflow, readable hero, all CTAs reachable.

### Task 3: The Roll page

**Files:**
- Modify: `the-roll/index.html`
- Modify: `assets/css/styles.css` (roll sections only)

- [ ] Explain the proposed format (downhill, uphill/family, wake) with “provisional” labels.
- [ ] Add draft rules, cheese note, what-to-wear, spectator guidance and safety requirements.
- [ ] Add an FAQ using native `<details>`.
- [ ] Add `action-cheese` image if available; otherwise a custom SVG course diagram.
- [ ] Verify FAQ works with JS disabled and all safety claims are qualified.

### Task 4: The Society page

**Files:**
- Modify: `the-society/index.html`
- Modify: `assets/css/styles.css` (society sections only)

- [ ] Tell the founding story honestly: new society, old tradition.
- [ ] Add founder feature with `founder-portrait` and the original `graham-davis.jpg` as a candid secondary image.
- [ ] Add the committee table with Graham as President and all other roles “Vacant”.
- [ ] Add the six-point founding charter and membership/volunteer copy.
- [ ] Verify no invented names, quotes or affiliations.

### Task 5: Visit page

**Files:**
- Modify: `visit/index.html`
- Modify: `assets/css/styles.css` (visit sections only)

- [ ] Add Devil’s Dyke context (100m deep V-shaped valley, National Trust land, chalk grassland).
- [ ] Add travel: bus 77, Brighton station, car, postcode BN1 8YJ, parking charges/limits, accessibility and dogs.
- [ ] Add “Respect the Downs” guidance and an outbound map link.
- [ ] Verify all practical details are framed as “check before travelling” and the event is not presented as confirmed.

### Task 6: Register page and form

**Files:**
- Modify: `register/index.html`
- Modify: `assets/js/site.js`
- Modify: `assets/css/styles.css` (form styles only)

**Interfaces:**
- Produces: `SOCIETY_EMAIL` constant in `assets/js/site.js`; form fields `name`, `email`, `interest`, `message`, `consent`; fallback `mailto:` link.

- [ ] Build the register/volunteer/committee form with clear “this opens your email app” copy.
- [ ] Add JS that composes a `mailto:` with subject and body from the fields; no network request.
- [ ] Add a visible fallback link and a privacy note (no data stored on the site).
- [ ] Gate the placeholder address: if `SOCIETY_EMAIL` contains `example.com`, show “Inbox being set up” instead of a dead mailto.
- [ ] Verify keyboard operation, labels, required fields and the no-JS fallback.

### Task 7: Sources, small print, 404 and SEO files

**Files:**
- Modify: `sources/index.html`, `404.html`
- Create: `sitemap.xml`, `robots.txt`, `site.webmanifest`
- Create: `assets/img/og-cover.png` (or reuse hero)

- [ ] List sources with links: BBC 2026 cheese rolling, BBC 2026 Devil’s Dyke egg roll, National Trust Devil’s Dyke, Wikipedia Cooper’s Hill, Brighton & Hove Buses 77.
- [ ] Add image credit/disclosure, “not affiliated” statement, unincorporated-association note, privacy and accessibility statements.
- [ ] Add per-page titles, meta descriptions, canonical URLs and Open Graph/Twitter tags.
- [ ] Add `sitemap.xml`, `robots.txt`, manifest and 404 page.
- [ ] Verify canonical URLs use `https://jungleberi.github.io/sussex-cheese-rolling/`.

### Task 8: Automated site checker

**Files:**
- Create: `scripts/check_site.py`

- [ ] Check every HTML file has `<title>`, meta description, canonical, one `h1`, a skip link, footer disclaimer, and no `http://` internal links.
- [ ] Check every local `href`/`src` resolves to an existing file or folder `index.html`.
- [ ] Check every `<img>` has non-empty `alt` and `width`/`height` or aspect-ratio class.
- [ ] Run `python scripts/check_site.py` and fix all failures.
- [ ] Commit the checker and the passing output in the README.

### Task 9: Visual and accessibility QA

**Files:**
- No new files; fix issues found.

- [ ] Serve locally and capture full-page screenshots at 360px, 768px and 1440px for every page.
- [ ] Check console for errors, failed requests and horizontal scroll.
- [ ] Check keyboard tab order, focus visibility, mobile nav, FAQ and form fallback.
- [ ] Run a Lighthouse/axe pass if available; otherwise manually check headings, landmarks, contrast and alt text.
- [ ] Compress images to reasonable web sizes and confirm no layout shift.

### Task 10: Publish to GitHub Pages

**Files:**
- No content changes unless deployment exposes a path bug.

- [ ] Initialise git, commit in logical chunks, create public repo `jungleberi/sussex-cheese-rolling`.
- [ ] Push `main`, enable Pages from `main` root, wait for the build.
- [ ] Verify `https://jungleberi.github.io/sussex-cheese-rolling/` and every subpage return 200 with assets.
- [ ] Add the live link and deployment notes to `README.md`; commit and push.

### Task 11: Research note and workspace pointer

**Files:**
- Create: `../research/sussex-cheese-rolling/README.md`, `../research/sussex-cheese-rolling/sources.md`
- Modify: `../research/README.md` (investigations table)

- [ ] Record the question, findings, sources and the live site link.
- [ ] Mark the research folder “Incubating” / spun out to the site repo.
- [ ] Add a row to the research root table and commit.
