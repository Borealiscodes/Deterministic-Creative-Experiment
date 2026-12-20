# Competing Registries Over Twelve Resin Pencils: WCAG 2.2 AAA Audit Limits and an HTML5 Canvas Parity Protocol (v3)

**Preprint Date:** December 20, 2026  
**Format:** Markdown Preprint (`.md`), Version 3  
**Context:** Experiment pairing a neurodivergent human rights defender returning to physical drawing tools after months away with a model framed as a zero-prior stochastic baseline.

---

## 1. Exact User Prompts (Chronological Record)

1. **Prompt 1:**
   > `I have an odd experiment/ art thingy I need help with`
2. **Prompt 2** *(submitted alongside the attached manuscript and five photos)*:
   > `The setup is you are a zero prior stochastic model. Along side a neurodivergent human rights defender who has not touched real art tools in month. I am trying to see if I treat drawing in deterministic ways. Define the tools based on my perception versus bics official colors versus you assigning hex pallette in a jsonl schema wtf happens. Does creativity die lol`
3. **Prompt 3:**
   > `Give me this as a .md preprint stating what my exact prompts were, what I fed you and what sources you quiered`
4. **Prompt 4:**
   > `Lol`
5. **Prompt 5:**
   > `Can you find bics official names`
6. **Prompt 6:**
   > `Give me a .md preprint confirming we ensured to check this and bic in addition to production of lighters makes children's art supplies that don't force a label`
7. **Prompt 7** *(submitted alongside notebook photo and GitHub repository page)*:
   > `Can you mathematically check which are WCAG-AAA compliant or would that be impossible based on using this repo and photos https://github.com/Borealiscodes/accessible-provenance-emblem`
8. **Prompt 8:**
   > `Give me a 3rd preprint that addresses this specifically with recommendations on how we can create a html5 canvas to test parity`

---

## 2. Inputs Provided by the User

### 2.1 Uploaded Document
* **Title:** *The Distributed Conditions of Intelligence* (author listed as Flyxion, Independent Researcher, dated December 2026; 182 PDF pages covering front matter, Parts I–VII, Chapters 1–25, and References `[1]`–`[50]`).

### 2.2 Uploaded Photographs
* Five photographs from Prompt 2: back of the **BIC Kids Tropicolors 2** 12-pack (EAN `3270220022503`), close-up of two blue barrels (`D6086`), lined notebook inventory (`1`–`13`, skipping `11`, beside 12 pencils), close-up of two green barrels (`26093` and `D6078`), and full 12-pencil lineup on light fabric.
* One re-submitted notebook inventory photo attached to Prompt 7.

### 2.3 External Repository Context Provided
* **`Borealiscodes/accessible-provenance-emblem`** README (`render_provenance_emblem.py`, author Borealis Serenity Hedling, ORCID `0009-0004-7968-5707`, MIT code / CC-BY-4.0 docs): specifies WCAG 2.2 AAA (`>= 7.0:1`), three built-in anti-halation theme backgrounds (`nocturnal`: `#0B0D12`, `daylight`: `#FAF8F5`, `monochrome`: `#121212`), and linear-light `3x3` LMS spectral projection auditing inside `src/contrast_audit.py` across CIE Trichromatic, Protanopic, Deuteranopic, and Tritanopic profiles.

---

## 3. Sources Queried and Scope Limits

* **Uploaded primary manuscript:** *The Distributed Conditions of Intelligence* (Flyxion, December 2026), specifically Chapter 1 (Definition 1.1), Chapter 2 (Definition 2.1, Theorem 2.2), Chapter 6 (Counterexample 6.6), Chapter 11 (Definition 11.1, Modeling Assumption 11.6), Chapter 12 (fidelity vs. empirical truth), and Chapter 18 (Theorem 18.1, Counterexample 18.4).
* **Prior manufacturer check (Prompt 5):** Confirmed that BIC publishes no official shade names for the 12-pack of BIC Kids Tropicolors 2 (EAN `3270220022503`, GTIN `03270220022503`, SKU `83256611`), recording it strictly as an unnamed assortment alongside BIC's disposable lighter manufacturing.
* **Repository visibility limit:** Only the repository README text was supplied in context; the exact floating-point entries of the `3x3` LMS matrices inside `src/contrast_audit.py` were not present. Accordingly, Section 4 reports exact standard WCAG 2.2 CIE Trichromatic relative-luminance contrast ratios on the estimated hex tokens, and marks the full four-profile LMS check as pending until `src/contrast_audit.py` is supplied.

---

## 4. Why Physical Certification Fails From Photos Alone (Conditional Audit)

Certifying physical pencils as WCAG 2.2 AAA compliant from smartphone photographs is impossible for three separate reasons:

1. **Unknown imaging transform:** Camera auto-white-balance, room illuminant spectrum, tone mapping, and specular reflection on the resin shafts map unknown physical reflectance spectra to uncalibrated sRGB pixels.
2. **Stroke-weight multiplicity:** A 2.9 mm wax-based pigment core spans a continuum of reflectance values from light hatch (mostly paper showing through) to heavy burnish (saturated wax layer). One flat hex cannot represent that interval.
3. **Missing LMS matrix entries:** Auditing simultaneously across CIE Trichromatic, Protanopic, Deuteranopic, and Tritanopic profiles requires the exact `3x3` linear-light projection matrices implemented in `src/contrast_audit.py`.

### Conditional CIE Trichromatic Contrast Ratios (Estimated Hex Tokens)

Computed using standard IEC 61966-2-1 sRGB linearization and relative luminance $L = 0.2126 R_{\text{lin}} + 0.7152 G_{\text{lin}} + 0.0722 B_{\text{lin}}$, with $C = (L_{\text{max}} + 0.05) / (L_{\text{min}} + 0.05)$ and threshold `>= 7.00:1`:

| Slot | User Label | Estimated Hex | `nocturnal` (`#0B0D12`) | `daylight` (`#FAF8F5`) | `monochrome` (`#121212`) |
| --- | --- | --- | --- | --- | --- |
| 1 | `red (above frame crop)` | `#C9382E` | 3.78:1 | 4.85:1 | 3.65:1 |
| 2 | `orange?` | `#D95B26` | 5.07:1 | 3.62:1 | 4.88:1 |
| 3 | `yellow` | `#E8B923` | 10.55:1 | 1.74:1 | 10.17:1 |
| 4 | `green (light)` | `#1E7A3A` | 3.61:1 | 5.08:1 | 3.48:1 |
| 5 | `green (dark)` | `#104735` | 1.83:1 | 10.03:1 | 1.76:1 |
| 6 | `blue (light)` | `#1A7EC2` | 4.45:1 | 4.12:1 | 4.29:1 |
| 7 | `blue (dark)` | `#273C8C` | 1.95:1 | 9.38:1 | 1.88:1 |
| 8 | `Indigo ?` | `#4D358A` | 2.03:1 | 9.04:1 | 1.96:1 |
| 9 | `lavender purplish?` | `#D98BA1` | 7.55:1 | 2.43:1 | 7.28:1 |
| 10 | `pink` | `#D65A8E` | 5.29:1 | 3.47:1 | 5.10:1 |
| 12 | `Brown` | `#593A2B` | 1.91:1 | 9.59:1 | 1.84:1 |
| 13 | `Black` | `#222326` | 1.24:1 | 14.82:1 | 1.19:1 |

* **Dark themes (`#0B0D12` and `#121212`):** Slots `3` (`#E8B923`) and `9` (`#D98BA1`) clear `7.00:1`, though slot `9` (`7.28:1` on `#121212`) sits close enough to the boundary that lighting error or LMS projection can flip it below threshold.
* **Light theme (`#FAF8F5`):** Slots `5` (`#104735`), `7` (`#273C8C`), `8` (`#4D358A`), `12` (`#593A2B`), and `13` (`#222326`) clear `7.00:1`.
* **Mid-luminance band:** Slots `1`, `2`, `4`, `6`, and `10` fall below `7.00:1` on all three backgrounds.

---

## 5. Recommendations for Building an HTML5 Canvas Parity Harness

To test parity between physical Tropicolors marks on paper and digital tokens without mistaking camera bias for pigment truth, build a single-file, zero-dependency HTML5 `<canvas>` test bench following six concrete rules:

1. **Photograph a physical swatch grid beside a known anchor:** On one sheet of the actual notebook paper, draw two boxes per pencil—one light hatch (low pressure) and one heavy burnish (high pressure)—right beside an unpainted paper square and a neutral mid-gray card (or printed `#808080` reference strip) under diffuse daylight.
2. **Sample median linear-light patches, never barrel pixels:** Load the photo into an offscreen `<canvas>` (`getContext("2d", { willReadFrequently: true })`), drag a small `16x16` region inside the *wax swatch* (not the glossy barrel), convert each pixel from sRGB to linear light, and take the per-channel median so specular highlights and paper fibers do not skew the estimate.
3. **Apply a single diagonal white-balance correction from the paper/gray anchor:** Scale `(R_lin, G_lin, B_lin)` by the ratio between your known anchor luminance and the sampled anchor patch before converting back to sRGB hex. Store both `raw_hex` and `wb_corrected_hex` plus the interquartile range (`iqr_luminance`) across the `16x16` sample.
4. **Render side-by-side parity bands across all three repo backgrounds:** Draw three horizontal strips (`#0B0D12`, `#FAF8F5`, `#121212`) on the display `<canvas>`. Inside each strip, plot each pencil as a *pair* of adjacent rectangles—`light_hatch` on the left and `heavy_burnish` on the right—so the canvas tests an interval of contrast `[C_min, C_max]` rather than a fake point value.
5. **Plug in the exact LMS matrices from `src/contrast_audit.py`:** Expose a JSON textarea or file picker that loads the `3x3` matrices directly from `Borealiscodes/accessible-provenance-emblem` (`src/contrast_audit.py`). Apply them in **linear-light** space (never gamma-encoded sRGB), clamp outputs to `[0, 1]`, recompute contrast for all four profiles, and flag a token as `AAA_PASS` only when `min(all 4 profiles) >= 7.0`.
6. **Export deterministic SHA-256 receipts matching the repo convention:** Serialize the canonical JSONL rows with sorted keys, zero trailing whitespace, and LF line endings, then hash the UTF-8 payload in-browser via `crypto.subtle.digest("SHA-256", bytes)`. Record `wb_anchor`, `stroke_pressure_class` (`"light_hatch"` or `"heavy_burnish"`), `matrix_source_sha256`, and per-profile contrast ratios so any rerun on identical swatch inputs yields byte-identical output.

### Minimal Core Helper (Drop-In Canvas Audit Snippet)

```js
function srgbToLinear(u8) {
  const c = u8 / 255;
  return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
}

function relativeLuminance(rgb) {
  const [r, g, b] = rgb.map(srgbToLinear);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

function contrastRatio(rgbA, rgbB) {
  const l1 = relativeLuminance(rgbA);
  const l2 = relativeLuminance(rgbB);
  return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
}

function samplePatchMedianRGB(ctx, x, y, size = 16) {
  const data = ctx.getImageData(x, y, size, size).data;
  const rs = [], gs = [], bs = [];
  for (let i = 0; i < data.length; i += 4) {
    rs.push(data[i]);
    gs.push(data[i + 1]);
    bs.push(data[i + 2]);
  }
  const med = (arr) => arr.sort((a, b) => a - b)[arr.length >> 1];
  return [med(rs), med(gs), med(bs)];
}
```
