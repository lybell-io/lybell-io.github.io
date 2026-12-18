# CLAUDE.md

Guidance for Claude (and humans) working in this repo. Keep it short and current:
when the structure or a decision changes, update this file in the same commit.

## What this is

Static website for **graphchain.org** (Lybell Graphchain Ltd), served by GitHub Pages
from the root of `main` (custom domain via `CNAME`). There is no server-side code.

- Root pages: `index.html`, `about.html`, `docs.html`, `privacy_policy.html`, `testnet_info.html`
- Shared assets: `css/styles.css`, `img/` (logos, favicons), `assets/wp.pdf` (whitepaper)
- Docs: Markdown in `docs/docs/*.md`, built by MkDocs (Material theme, config `docs/mkdocs.yml`)
  into `site/docs/`, which is committed and served at `graphchain.org/site/docs/`
- `docs/index.html` is a no-JS redirect so `graphchain.org/docs/` lands on `/site/docs/`
- `.nojekyll` turns off Jekyll on GitHub Pages. Keep it: without it Jekyll renders `.md`
  files with a theme that loads third-party JS (anchor-js from cdnjs)
- `docs/site/`, `index.html.bak` and `testnet_info.html` are legacy leftovers, not linked from
  anywhere (still publicly reachable; left in place deliberately)

## Security posture (direction of travel)

The goal is a **plain HTML + CSS site with no JavaScript** and as few third-party
requests as possible. This is a crypto project, so a compromised third-party script
(for example one that swaps wallet addresses or injects a fake form) is the main risk to
design out.

When editing:
- Do not add `<script>` tags, inline event handlers (`onclick=` etc.), or JS-dependent features.
  Use CSS (`:hover`, `:target`, `<details>`) for interactivity.
- Do not add new third-party CDNs, fonts, analytics, embeds or iframes. Prefer self-hosted files.
- External links that open a new tab should use `rel="noopener noreferrer"`.
- Link to `https://` URLs only, never raw IP addresses.
- Keep the privacy policy truthful: if anything new contacts a third party, the policy must say so.

Current state:
- The root pages use no JavaScript and make no third-party requests. Each one carries a
  `Content-Security-Policy` meta tag (`default-src 'self'; script-src 'none'; ...`), so the
  browser refuses any script, inline `<style>`, `style=` attribute, or off-site CSS, font
  or image. Put styling in `css/`; copy the CSP tag into any new root page.
- `index.html` is styled by `css/home.css`; the other root pages use `css/styles.css`.
  Both load `css/fonts.css` (self-hosted Cutive Mono in `fonts/`, OFL licence alongside).
- The docs (MkDocs Material, `site/docs/`) keep their JavaScript deliberately, for the look
  and search. It is self-hosted from this repo and pinned by `requirements.txt`; the docs
  make no third-party requests either:
  - `theme.font: false` stops Material loading Google Fonts; Roboto and Roboto Mono are
    self-hosted (`docs/docs/fonts/`, `docs/docs/stylesheets/fonts.css` via `extra_css`).
  - Mermaid is disabled (it loads its script from a CDN). Draw diagrams as static SVG in
    `docs/docs/img/` (see `dag-example.svg`) and do not re-add the mermaid custom fence.
  - The Import GRAPHC page deliberately has no "Add to MetaMask" (EIP-747) button: it would be
    the site's own wallet-facing script. Manual steps + the theme's copy button instead.
    Discuss with the user before adding any wallet interaction.
  - Don't add MkDocs plugins or theme features that fetch from CDNs. After upgrading
    MkDocs/Material, rebuild and check the pages make no off-site requests.

## Working conventions

- Keep pages hand-editable: one file per page, shared look via `css/styles.css`.
- Contact addresses currently in use: `hello@lybell.io`, `contact@lybell.io`, `support@lybell.io`.
  Check with the user before adding another.
- The testnet explorer is `https://testnet.graphchain.org/`.
- Don't commit build environments (`/venv` is gitignored) or secrets.

## Docs build (while MkDocs is still in use)

```bash
pip install -r requirements.txt
cd docs && python -m mkdocs build   # writes ../site/docs
```

Commit the regenerated `site/docs/` with the Markdown change.

## Token figures

`docs/docs/tokens.md` and `docs/docs/import-token.md` are **generated**: never edit them by hand.
The GRAPHC ERC-20 details (contract address, symbol, decimals, Etherscan link) live in
`docs/tokens/graphc.yml`; the build checks the address's EIP-55 checksum, so a typo fails the build.

 The inputs live in
`docs/tokens/tokens.yml` (supply, yearly weighting, allocations, inflation), the wording in
`docs/tokens/tokens.template.md`, and `docs/tokens/build_tokens.py` calculates every figure:

```bash
./venv/bin/python docs/tokens/build_tokens.py          # regenerate tokens.md
./venv/bin/python docs/tokens/build_tokens.py --check  # verify it is up to date
```

Then rebuild the docs as above. The script refuses inconsistent inputs (weightings not
summing to 0, allocations not summing to 100%, and so on).

Agreed model: supply 2^28 = 268,435,456 whole tokens; 6.5% investors, 3.5% developers,
7% network development (2/3/2% of supply in years 1-3), 83% validator rewards issued over
6 years with weightings +10/+5/0/0/-5/-10% applied to the validator allocation; 3% annual
inflation from year 7 (subject to confirmation), fortnightly figures use 26 per year.
All amounts are whole tokens split by largest remainder, so every table reconciles exactly;
`expected_allocation_tokens` in `tokens.yml` pins the agreed allocation figures.
