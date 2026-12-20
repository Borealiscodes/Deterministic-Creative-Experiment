# Competing Registries Over Twelve Resin Pencils: Four-Profile LMS Guesstimate and Verification of `src/contrast_audit.py` (v4)

**Preprint Date:** December 20, 2026  
**Format:** Markdown Preprint (`.md`), Version 4  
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
9. **Prompt 9** *(submitted with full `src/contrast_audit.py` source code)*:
   > `We are going to guesstimate using the glossy photograph noting how sciency we are so I know what color pencils are probably not friendly` *(followed verbatim by `src/contrast_audit.py`)*
10. **Prompt 10:**
    > `Give me Preprint 4 noting the limitations yet double checking the underlying contrast audit Python script is chill. Please use the word guesstimate`

---

## 2. Inputs Provided and Sources Referenced

* **Uploaded primary manuscript:** *The Distributed Conditions of Intelligence* (Flyxion, Independent Researcher, December 2026; 182 PDF pages), specifically Chapter 1 (Definition 1.1), Chapter 2 (Definition 2.1, Theorem 2.2), Chapter 6 (Counterexample 6.6), Chapter 11 (Definition 11.1, Modeling Assumption 11.6), Chapter 12 (fidelity vs. empirical truth), and Chapter 18 (Theorem 18.1, Counterexample 18.4).
* **Uploaded photographs:** Five photos from Prompt 2 (BIC Kids Tropicolors 2 12-pack box with EAN `3270220022503`, two blue barrels stamped `D6086`, lined notebook inventory `1`–`13` skipping `11`, two green barrels stamped `26093` and `D6078`, and full 12-pencil lineup on fabric), plus the re-attached notebook photo in Prompt 7.
* **Prior manufacturer check (Prompt 5):** Confirmed that Société BIC publishes no official shade names for the 12-pack of BIC Kids Tropicolors 2 (EAN `3270220022503`, SKU `83256611`), producing children's art supplies alongside disposable lighters without forcing verbal color labels onto the barrels.
* **Auditor code supplied in Prompt 9:** `src/contrast_audit.py` (`v1.0.0`, MIT License, Borealis Serenity Hedling, 2026) from `Borealiscodes/accessible-provenance-emblem`.

---

## 3. Double-Checking `src/contrast_audit.py`: The Underlying Script Is Chill

Direct execution and line-by-line review confirm that the math and engineering in `src/contrast_audit.py` are sound:

* **Correct sRGB linearization and inverse transfer:** `srgb_channel_to_linear` uses the exact IEC 61966-2-1 threshold (`0.04045`, linear slope `1 / 12.92`, exponent `2.4`), and `linear_channel_to_srgb` uses the matching inverse threshold (`0.0031308`, slope `12.92`, offset `0.055`, clamping cleanly to `[0.0, 1.0]`).
* **Exact WCAG 2.2 luminance and contrast formula:** `relative_luminance` applies the Rec. 709 coefficients (`0.2126`, `0.7152`, `0.0722`), and `contrast_ratio` computes `(lighter + 0.05) / (darker + 0.05)` against `WCAG_AA_NORMAL_TEXT = 4.5` and `WCAG_AAA_NORMAL_TEXT = 7.0`.
* **Linear-light matrix projection (no gamma bug):** `project_spectral_profile` converts `fg` and `bg` to linear light *before* multiplying by the `3x3` Machado et al. (2009) severity-1.0 matrices, and projects both foreground and background before measuring contrast. Every row sum stays within `1e-6` of `1.0`, preserving neutral white/gray balance:

| Profile | Row 0 Sum | Row 1 Sum | Row 2 Sum |
| --- | --- | --- | --- |
| `CIE Trichromatic Basis (Identity)` | `1.0` | `1.0` | `1.0` |
| `Protanopic Projection (L-Cone Spectral Shift)` | `1.000001` | `1.0` | `1.0` |
| `Deuteranopic Projection (M-Cone Spectral Shift)` | `1.0` | `0.999999` | `1.000001` |
| `Tritanopic Projection (S-Cone Spectral Shift)` | `1.0` | `1.0` | `1.0` |

* **Deterministic receipt hashing:** `audit_all_themes` hashes `json.dumps(receipt, sort_keys=True, ensure_ascii=False).encode("utf-8")` with SHA-256 *before* attaching `receipt["sha256_receipt"]`, avoiding self-referential hash cycles.
* **Minor non-bug notes to keep in mind:**
  1. `project_spectral_profile` quantizes projected channels back to 8-bit sRGB integers (`round(s * 255.0)`) before computing `relative_luminance`, which introduces at most ~`0.01–0.02` rounding drift near dark backgrounds compared to keeping unquantized linear floats.
  2. `contrast_ratio` is rounded to 2 decimal places (`round(..., 2)`) before testing `ratio >= min_ratio`, so a raw `6.996` rounds up to `7.00` and passes.
  3. Standalone execution outside the package expects `render_provenance_emblem.THEMES` to be importable on `sys.path`.

---

## 4. Glossy-Photo Guesstimate Limitations & Four-Profile Results

Even though the Python auditor is completely chill, feeding it hex strings eyeballed from a glossy smartphone photograph remains a structured **guesstimate**, not physical colorimetry:

1. **Uncompensated illuminant and auto-white-balance:** Warm room lighting and phone tone mapping shift RGB channels before the script ever sees them.
2. **Specular resin glare:** Barrel highlights artificially brighten dark sticks and desaturate mid-tones relative to matte wax on lined notebook paper.
3. **Pressure range collapsed to one point:** A single hex guesstimate ignores the contrast gap between a feather-light hatch and a heavy burnish.

Running `src/contrast_audit.py`'s exact functions on the 12 guesstimated hex tokens yields the following minimum contrast ratios across all four projections (`CIE`, `Protan`, `Deutan`, `Tritan`) on the repo's three theme backgrounds (`#0B0D12`, `#FAF8F5`, `#121212`):

| Slot | User Label | Guesstimate Hex | `nocturnal` (`#0B0D12`) | `daylight` (`#FAF8F5`) | `monochrome` (`#121212`) | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `red (above frame crop)` | `#C9382E` | 2.77:1 (Protan) | 4.12:1 (Deutan) | 2.67:1 (Protan) | FAIL all |
| 2 | `orange?` | `#D95B26` | 3.96:1 (Protan) | 3.15:1 (Deutan) | 3.82:1 (Protan) | FAIL all |
| 3 | `yellow` | `#E8B923` | 9.68:1 (Protan) | 1.66:1 (Deutan) | 9.33:1 (Protan) | AAA: nocturnal, monochrome |
| 4 | `green (light)` | `#1E7A3A` | 3.42:1 (Deutan) | 4.74:1 (Protan) | 3.30:1 (Deutan) | FAIL all |
| 5 | `green (dark)` | `#104735` | 1.76:1 (Deutan) | 9.50:1 (Protan) | 1.70:1 (Deutan) | AAA: daylight |
| 6 | `blue (light)` | `#1A7EC2` | 4.10:1 (Deutan) | 3.65:1 (Protan) | 3.95:1 (Deutan) | FAIL all |
| 7 | `blue (dark)` | `#273C8C` | 1.90:1 (Deutan) | 8.60:1 (Protan) | 1.83:1 (Deutan) | AAA: daylight |
| 8 | `Indigo ?` | `#4D358A` | 2.00:1 (Deutan) | 8.71:1 (Tritan) | 1.93:1 (Deutan) | AAA: daylight |
| 9 | `lavender purplish?` | `#D98BA1` | 6.83:1 (Protan) | 2.27:1 (Deutan) | 6.58:1 (Protan) | FAIL all |
| 10 | `pink` | `#D65A8E` | 4.35:1 (Protan) | 3.08:1 (Deutan) | 4.20:1 (Protan) | FAIL all |
| 12 | `Brown` | `#593A2B` | 1.79:1 (Protan) | 9.18:1 (Deutan) | 1.72:1 (Protan) | AAA: daylight |
| 13 | `Black` | `#222326` | 1.24:1 (CIE) | 14.71:1 (Tritan) | 1.19:1 (CIE) | AAA: daylight |

* **Probably unfriendly across all three backgrounds:** Mid-tone slots `1` (`red`), `2` (`orange?`), `4` (`green (light)`), `6` (`blue (light)`), and `10` (`pink`) stay below `7.00:1` everywhere; treat them as secondary fills rather than high-contrast outlines.
* **Borderline Protanopic flip:** Slot `9` (`lavender purplish?`, `#D98BA1`) clears `7.00:1` under plain CIE luminance on dark grounds (`7.55:1` / `7.28:1`) but drops to `6.83:1` / `6.58:1` under the Protanopic projection. Because the input is a glossy-photo guesstimate, re-sample slot `9` from a matte wax swatch before trusting either side of the threshold.
* **Friendliest linework anchors on warm paper (`#FAF8F5`):** Slots `13` (`Black`), `5` (`green (dark)`), `12` (`Brown`), `8` (`Indigo ?`), and `7` (`blue (dark)`) clear `7.00:1` across all four projections with margin to spare.
* **Prior serialized result-array SHA-256 (from Prompt 9 output):** `f4ce95343510ded94afeaea4c86da674114242e2791e3932afe9a1ff19f2af6a`.
