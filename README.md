# Nullary() — developer field notes
GitHub Pages-ready personal portfolio for the public alias Nullary0. This source is a private review candidate, not an already deployed website.

## Open locally
Extract the archive. Open `index.html` in a browser; no package installation or server is required. Alternatively, `python -m http.server 8000` and open `http://localhost:8000`.
Everything on the page uses local static assets; only explicit outgoing repository and evidence links leave the page.

## Publish after review
Use a repository named `Nullary0.github.io` (or an existing user-site repository). Copy these files into its intended publishing source, commit after owner review, and select main/root in Settings → Pages. Relative paths also support a project Pages subdirectory.

## Data and design
Versions/descriptions are a snapshot of five public releases on 2026-12-27. The two-state MatrixProof console replays verified command output from ContextCheckpoint public run 52113329849, attempt 1; it is not an in-browser Python runtime. The two manifests capture the different required job lists; use the full public jobs export linked in the page to reproduce. No device or account information is collected.
The original geometric mark and icon drawings are local SVG; Barlow Condensed and Jost are redistributed under included SIL OFL licenses. The design takes its amber accent from the alias's avatar but redistributes no third-party character imagery.

## Verification
Optional tests: `python tests/smoke.py`. Browser tests require Playwright for Python and Chromium. Set `CHROMIUM_PATH` to an installed executable if needed. The website itself has no runtime dependencies.
