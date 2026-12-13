# Sussex Cheese Rolling Society — Website Design

**Date:** 2026-12-13  
**Status:** Approved in conversation (content, plan and visual direction A)  
**Repo:** `jungleberi/sussex-cheese-rolling` (public, GitHub Pages)

## Intent

Give a new Sussex Cheese Rolling Society a credible, memorable home before its first event exists. The site should turn a good idea into something people can understand, trust and join — without pretending a race has been approved, insured or scheduled.

The tone is dry, affectionate and slightly absurd: a real local institution with a wink, not a stunt page.

## Audience

- People near Brighton and the South Downs who would watch, volunteer or take part.
- Friends and neighbours who need a clear “what is this?” explanation.
- Local businesses, landowners and potential sponsors who need to see that the organisers are serious about safety and permission.
- The founder, who needs a link he can share.

## Goals

1. Explain the idea in under thirty seconds.
2. Make the founding status unmistakable.
3. Collect names of interested competitors, spectators and volunteers.
4. Show that safety, landowner permission and insurance are being taken seriously.
5. Look professional enough to share publicly and to approach the National Trust or a sponsor.

## Non-goals

- Selling tickets or accepting entries before an event is approved.
- Claiming a date, venue agreement, charity status or affiliation that does not exist.
- Becoming a news blog or a full CMS.
- Reproducing Cooper’s Hill’s event or branding.

## Constraints

- Public GitHub repository, deployed with GitHub Pages.
- No server-side code, no database, no build step.
- No tracking, cookies or third-party analytics.
- Must work as plain static files and remain easy for a non-developer to edit.
- Must be honest about the founding stage and the National Trust land at Devil’s Dyke.
- Must use Graham Davis’s supplied photograph as the basis for the imagery, with clear disclosure that the action images are illustrative.

## Approaches considered

### Build

1. **Hand-written static HTML/CSS/JS (chosen).** Six pages, shared stylesheet and a small progressive-enhancement script. No build step, no dependencies, fast on GitHub Pages, easy to edit.
2. **Astro or Eleventy.** Worth it only with a news archive, many contributors or content collections. Adds tooling and a build step for no current benefit.
3. **Site builder (Framer/Carrd).** Easier for a non-technical editor, but breaks the GitHub Pages requirement and adds a subscription.

### Visual direction

1. **Chalk & Cheese (chosen).** Chalk-cream paper, flint-black text, Double Gloucester orange, downland green. Fraunces display serif, Inter body, IBM Plex Mono labels. Contour lines, a custom cheese-wheel mark, arch-framed photography. Warm, editorial, local-institution energy.
2. **Race Poster.** Black/orange, big sans type, race-bib numbers. High energy, but more event than society and it dates faster.
3. **Victorian Pastiche.** Aged paper and engraved borders. Funny once, but risks making the safety message feel like a joke.

## Site structure

```
/                 Home — idea, status, plan, founder, CTA
/the-roll/        Format, rules, cheese, safety, spectator guide, FAQ
/the-society/     Story, founder, committee, charter, membership
/visit/           Devil's Dyke, travel, parking, accessibility, respect for the Downs
/register/        Register interest, volunteer, committee nominations
/sources/         Sources, image credits, small print, privacy, accessibility
/404.html         Not found
```

Shared shell: masthead, navigation, footer disclaimer, skip link. Each page has its own `<title>`, meta description, canonical URL and Open Graph tags.

## Content principles

- **Status first.** “Founding season · first roll TBC” appears in the hero and footer.
- **No fake history.** Founded 2026. The tradition is old; this society is not.
- **No fake facts.** Dates are “target” or “provisional”; permissions are “pending”; entries are “not open”.
- **Safety is part of the appeal.** A society, not a stunt. The site names the things that must exist before a race: landowner agreement, insurance, risk assessment, marshals, medical cover, a designed course and a weather plan.
- **Local specificity.** Devil’s Dyke, the South Downs, the 30-year Easter egg roll, bus 77, chalk grassland, Sussex cheese.
- **A clear ask.** Register interest, volunteer, or nominate yourself for a vacant committee role.

## Key copy

- Hero: “Cheese. Gravity. Sussex.”
- Sub: “The Sussex Cheese Rolling Society is being founded to bring a proper cheese roll to the South Downs. There is no date yet. There is a plan, a founder, and a cheese to be named.”
- Status: “Founding season · First roll: Spring Bank Holiday 2027 (provisional) · Venue: Devil’s Dyke (permission required) · Entries: not open.”
- Safety line: “The society exists. The race does not. Yet.”
- Footer: “Not affiliated with the National Trust, the South Downs National Park Authority, or any other cheese-rolling event.”

## Visual system

- **Palette:** chalk `#F3EEE2`, paper `#FAF6EC`, flint `#1C1F1A`, soft ink `#4B5147`, cheese `#D96B2B`, dark cheese `#A8461E`, downland `#46553B`, sky `#CFDEDB`.
- **Type:** Fraunces (display), Inter (body), IBM Plex Mono (labels/status).
- **Mark:** a cheese wheel with a cut wedge and ribbon, drawn as SVG; also used as the favicon.
- **Texture:** a subtle paper grain overlay and contour-line SVG, both decorative and low-contrast.
- **Photography:** action images are AI-assisted illustrations based on Graham’s photo; the original snapshot appears as a candid founder image. Captions and the sources page disclose this.
- **Layout:** generous margins, 12-column grid on desktop, single column on mobile, 1px rules instead of heavy shadows, arch-topped photo frames, numbered section labels.
- **Motion:** restrained reveal and ticker motion; disabled under `prefers-reduced-motion`.

## Imagery plan

Generated from the supplied photograph of Graham Davis:

1. Wide hero: low-angle sprint down a chalk slope, cheese airborne ahead, South Downs light.
2. Vertical action: mid-stride chase, cheese blurred in the foreground, for The Roll page.
3. Finish: Graham holding the cheese aloft, muddy and laughing, for Register/Society.
4. Environmental founder portrait: hilltop portrait for The Society.

The original photograph is retained at `assets/img/graham-davis.jpg` and used as a candid secondary image.

## Technical

- Static HTML5, one shared CSS file, one small JS file.
- No frameworks, no bundler, no npm dependencies at runtime.
- Progressive enhancement: navigation and FAQ work without JS; the register form falls back to a mailto link.
- `prefers-reduced-motion`, visible focus states, semantic landmarks, skip link, alt text, AA contrast.
- `sitemap.xml`, `robots.txt`, `.nojekyll`, SVG favicon, Open Graph image.
- A Python standard-library link/meta checker in `scripts/check_site.py` for pre-deploy verification.

## Deployment

- New sibling repo at `../sussex-cheese-rolling`, not inside `research/`.
- Public GitHub repo `jungleberi/sussex-cheese-rolling`.
- GitHub Pages deployed by GitHub Actions (`.github/workflows/pages.yml`),
  staging the public files into `_site` and deploying atomically. The site
  started on the legacy branch build and moved to Actions after intermittent
  0-byte directory pages during deploys.
- Expected URL: `https://jungleberi.github.io/sussex-cheese-rolling/`.
- A short research note in `research/sussex-cheese-rolling/` points at the live site and records the sources.

## Success

- A first-time visitor can say what the society is, where it would happen and whether they can enter.
- The page looks good enough to share on local social media and to send to a landowner or sponsor.
- No claim on the site is false or unsupported.
- The site passes the link/meta checker, has no console errors, and is usable at 360px, 768px and 1440px.

## Open items

- **Register route.** The public GitHub issue template is the live registration route until the society has an email inbox. The email form is built but disabled; the README records the one-line change to enable it.
- First-roll target to be confirmed by the committee: Spring Bank Holiday 2027 is presented as provisional.
- Landowner permission and insurance are not yet in place and are described as required throughout.
