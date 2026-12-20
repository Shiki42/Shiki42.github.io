# Shuyuan Hu — Research homepage

A continuous editorial homepage with a fixed forest photograph, a soft fog-white veil, and clear research content. Plain HTML, CSS, and JavaScript; no Jekyll, framework, package manager, build dependency, or runtime CDN.

## Preview

```sh
python3 -m http.server 4173 --bind 127.0.0.1
```

Open `http://127.0.0.1:4173`.

## Edit

- `index.html`: quotation, biography, research directions, two selected publications, two open-source projects, three additional publications, news, and contact details.
- `assets/css/site.css`: typography, responsive layout, and color, grain, and reveal variables in `:root`.
- `assets/js/site.js`: mobile navigation and quiet one-time content reveals.
- `assets/bibliography/publications.bib`: the five researcher publication entries.
- `DESIGN.md`: visual system and reading structure.

All original researcher photographs, publication figures, and research PDFs are preserved. Display figures use exact lossless WebP. The original Evo-RLT rollout GIF is linked from a static preview, so it does not introduce uncontrolled movement. Latin fonts are self-hosted with their SIL Open Font Licenses. The Chinese name uses system PingFang SC at weight 300 with 0.24em letter spacing. The portrait is 150% of its previous desktop width and sits closer to the biography. Opening the native Beyond the lab disclosure crossfades from the original portrait to the supplied skiing photograph, smoothly resizes the frame to preserve each photo’s aspect ratio, and reveals personal interests. Its label changes to Back to lab; closing it fades back to the original portrait. Photos retain their original colors and contrast. Reduced-motion mode switches immediately.

The forest photograph stays fixed and static behind the whole page under a light fog-white veil. There is no continuous animation: the animated mist layers were removed because they kept the GPU compositing every frame and made the page stutter on ordinary laptops. Do not reintroduce looping background animation. Reduced-motion mode shows all content immediately. Body text and scientific figures are never blurred.

## Publish

GitHub Pages serves `main` from the repository root. `.nojekyll` makes this a static publication. Push reviewed changes to `main`; no custom deployment workflow or generated publishing branch is needed. The website is available at `https://shiki42.github.io/`.

## Validation

Validate desktop, 390px and 320px mobile layouts, and 200% text enlargement. Check navigation and Escape focus return, the fixed forest background, reduced motion, abstract disclosures, figure loading, local references, complete bibliography, PDF responses, and the deployed public page.
