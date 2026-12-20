# 🎨📐 Deterministic-Creative-Experiment

> *"What happens when you treat drawing like a pipeline"* — spoiler: you end up auditing 12 unlabeled kids' pencils with 3×3 retinal cone matrices before drawing a single stick figure. Yes, I will do some actual drawings soon lol. ✏️

Certified **100% pure uncreative slop** 😉 — strictly zero vibes, maximum JSONL receipts, and a WebAudio pentatonic chime that gently judges your crayon choices.

## 📄 Preprints (`Ze-Artificial-Perception/`)

All four iterative preprints (`v1` through `v4`) live inside `Ze-Artificial-Perception/`, tracking the escalation from a notebook tally of **BIC Kids Tropicolors 2** (`EAN 3270220022503`, `SKU 83256611`) to a four-profile WCAG 2.2 AAA audit:

* **v1:** Compares three competing registries over the same 12 wood-free resin pencils — handwritten observer labels, BIC's unnamed assortment (`null`), and glossy-photo hex estimates.
* **v2:** Logs distributor and product checks confirming Société BIC makes children's art supplies alongside disposable lighters without forcing official verbal shade names onto the barrels (`unlisted_assortment`).
* **v3:** Draws the boundary between conditional hex math and physical pigment on paper, and specs out an HTML5 `<canvas>` parity harness.
* **v4:** Runs the exact `3×3` linear-light projection matrices from `src/contrast_audit.py` on the glossy-photo guesstimates, catching slot `9` (`lavender purplish?`, `#D98BA1`) flipping under `7.0:1` on Protanopia (`6.83:1` on `#0B0D12`, `6.58:1` on `#121212`).

## 🗂️ Codebase Layout

* `index.html` — Single-file **Tropicolors × Washi Parity Studio**: ruled *washi* canvas (`Washi Daylight #FAF8F5`, `Nocturnal #0B0D12`, `Monochrome #121212`), visual swatch buttons with live `AAA OK` / `NOT AAA` markers, muteable *Yo*-scale pentatonic tap chimes, five brushes (`Shodō Kasure`, `Honeycomb`, `Mandala Ripple`, `Meadow Spiral`, `Hyperbolic Saddle`), and SHA-256 JSONL receipt export.
* `tests/test_studio.py` — Zero-dependency `unittest` suite checking the inline `<script>` escape (`.join("\n")`), optional `node --check` validation, `3×3` matrix row sums, all 12 unlabeled slots, AAA pass sets (`[5, 7, 8, 12, 13]` on daylight, `[3]` on nocturnal), and deterministic SHA-256 hashing.
* `Ze-Artificial-Perception/` — Preprint archive (`v1`–`v4`).
* `Ze-Toolz/` — Companion tooling directory.

## 🧬 Repository Lineage

* `Borealiscodes/accessible-provenance-emblem` — Supplies `src/contrast_audit.py` (`CIE`, `Protan`, `Deutan`, `Tritan` linear-light `3×3` matrices), the three theme grounds, the `≥ 7.0:1` AAA gate, and SHA-256 audit receipts.
* `Borealiscodes/NDH-Canvas-Engine` — Inspires the geometric brush modes (`Honeycomb`, `Mandala Ripple`, `Meadow Spiral`, `Hyperbolic Saddle`).
* `Borealiscodes/Okami-Shodo-Enso-Canvas` — Inspires the textured *washi* surface, velocity-tapered *kasure* filaments, and *Yo*-scale pentatonic chimes.

## 🪞 Why Flyxion's Preprint Was the Foil

Flyxion's *The Distributed Conditions of Intelligence* (December 2026) splits constrained generative systems into source $S$, background $\mathsf{K}$, randomness $U$, task maps $\phi$, lossy descriptions $\pi$, and provenance ledgers — and separates mathematical theorems (`T`) from empirical claims (`E`). Dropping a cheap pack of unlabeled kids' pencils into that formal machinery exposes every seam right away:

* **Task maps are observer-relative:** Handwritten labels (`Indigo ?`, `green (light)`) partition the pack differently than a flat 24-bit hex code.
* **Background $\mathsf{K}$ isn't omniscient:** BIC doesn't even publish shade names for the pack, so there is no hidden manufacturer dictionary to appeal to.
* **Math vs. room lighting:** A contrast script can be completely solid while still operating on a glossy bedroom-sheet photo guesstimate.

## 🤪 The Absurdity vs. The Actual Value

On paper, spinning up formal verification, matrix projections, and SHA-256 receipts just to pick up a brown colored pencil after months away from real art tools is peak over-engineered comedy — unmistakable uncreative slop 😉. Underneath the bit, though, it actually works as a low-friction ramp back to drawing: it separates verifiable code math from uncalibrated camera input, flags mid-tone pencils that wash out across color-vision profiles before they carry key linework, and leaves all the messy motor noise $U$ to your wrist once the real wax hits paper.

## 🚀 Local Loopback Test (Termux SOP)

```bash
git clone --depth 1 --filter=blob:limit=1m git@github.com:Borealiscodes/Deterministic-Creative-Experiment.git ~/Deterministic-Creative-Experiment
cd ~/Deterministic-Creative-Experiment
python3 -m unittest discover -s tests -v && python3 -m http.server 8080 --bind 127.0.0.1
```
