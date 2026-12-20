# Competing Registries Over Twelve Unlabeled Colored Pencils (Preprint v6)

**Subtitle:** Designing a Zero-Training `switchboard-bench` Phase 2.2 (`v0.2.2`) Measurement Gate, Evaluating Whether Phase 3 Tracks A–D Are Worth Running, and Connecting Sparse-ID JSONL Registries to Witness Literature  
**Date:** December 21, 2026  
**Archive Target:** `Ze-Artificial-Perception/tropicolors-competing-registries-preprint-v6.md`  
**Subject Artifact:** BIC Kids Tropicolors 2 (12 wood-free resin pencils, EAN `3270220022503`, SKU `83256611`)  
**Companion Systems:** `Borealiscodes/switchboard-bench` (`v0.2.1`), `Borealiscodes/NDH-Meta-Systems` (`Cross-Compatibility-Spine.md`), `Borealiscodes/accessible-provenance-emblem` (`src/contrast_audit.py`)  
**Foil Manuscript:** Flyxion, *The Distributed Conditions of Intelligence* (December 2026)  

---

## Abstract

Preprint v5 showed that keeping the skipped handwritten slot `11` (`{1..10, 12, 13}`) as an explicit JSONL field rather than renumbering to dense array positions `1..12` prevents silent off-by-one misattribution (`PENCILS[12 - 1]` returning `Black` instead of `Brown`) and isolates source identity from runtime indexing. Putting that modest ledger rule next to `switchboard-bench` (`v0.2.1`) and Flyxion's *The Distributed Conditions of Intelligence* (December 2026) sharpens both sides of the boundary: explicit JSONL IDs protect provenance and withdrawal bookkeeping, yet cannot rescue an `n = 8` evaluation suite where a single flipped answer swings `p1_milli` by `125` points against a `50` milli-point promotion gate. This preprint specifies a minimal, zero-training Phase 2.2 (`v0.2.2`) measurement gate, assesses which Phase 3 tracks (`A`, `B`, `C`, `D`) merit compute on constrained hardware, and explains why refusing to silently "tidy up" a skipped pencil slot mirrors core evidentiary rules in human-rights and witness literature.

---

## 1. What a Phase 2.2 (`v0.2.2`) Experiment Looks Like

Phase 2.2 is strictly a **measurement-repair gate**, not a model-training phase. Its job is to remove harness artifacts before spending CPU or GPU hours on Phase 3 Tracks A–D.

| Component | Exact `v0.2.2` Protocol | Deterministic Pass Criterion |
| :--- | :--- | :--- |
| **1. Integer milli-point arithmetic** | Replace float truncation `int((hits / total) * 1000)` in `compute_receipt_metrics` with integer floor division `(hits * 1000) // total` across Python and `crates/ternary_oracle`. | `FP_OPS = 0`; Python and Rust agree identically (`5/8 -> 625`, `2/3 -> 666`). |
| **2. All-cyclic slot rotation** | Evaluate the frozen `v0.2.1` arms (`bm25f_prox_rrf`, `qwen05b_fp32`, `qwen05b_int8`, `qwen05b_ternary_ptq`) across all `3` cyclic candidate shifts `(A,B,C) -> (B,C,A) -> (C,A,B)` on the existing `8` fixtures (`24` scored rows). | Logs per-rotation `p1_milli`, `unestablished_f1_milli`, and max spread without altering weights. |
| **3. Canonical spine ingest gate** | Filter inputs through the `Cross-Compatibility-Spine.md` contract (`record_id`, `register == "primary"`, `status`, `forum`, `raw_token`, `iso_date`, `verbatim_span`, `sha256`, `derived_from`). | Rejects rows missing explicit `record_id` or tagged `register != "primary"`; never renumbers sparse IDs. |
| **4. Measured lexical wall time** | Record actual CPU wall-clock timing for `bm25f_prox_rrf` on the same runner used for neural arms (filling the blank `—` cell in `Phase2.1.md`). | Replaces estimated `~1 ms` note with measured integer microsecond receipts. |
| **5. Power disclosure** | Print the discrete resolution step (`1000 // n` milli-points per fixture) beside every gate verdict, paired with Flyxion's Hoeffding separation bound $k \ge 2 \ln(4/\eta) / \delta^2$ (Theorem 21.7). | At $\delta = 0.05, \eta = 0.05$, flags that resolving a `50` milli-point margin requires `k = 3,506` independent items per arm (`877` at $\delta = 0.10$). |

On `n = 8` fixtures and $\sigma = 1/2$, Flyxion's adaptive-transcript budget (Theorem 20.3, $\varepsilon^2 k / (2\sigma^2)$) allows only `0.04` nats at $\varepsilon = 0.05$—far less than a single binary choice ($\ln 2 \approx 0.693$ nats). Phase 2.2 therefore treats the `8`-fixture suite strictly as a **deterministic regression smoke test**, never as a statistical promotion claim.

---

## 2. Are Phase 3 Tracks A–D Worth Doing?

| Track | Core Mechanism | Worth Doing? | Reasoning |
| :--- | :--- | :--- | :--- |
| **Track A (`v0.3.0-track-a`)** — Lexical-Neural Cascade | Run `bm25f_prox_rrf` first; escalate `FABRICATED_ENTITY` / `RECALL_BELOW_THRESHOLD` to zero-shot `qwen05b_fp32`. | **Yes (first, cheap)** | Zero training cost; tests directly whether escalating lexical abstentions captures `p03_paraphrase_redaction -> doc_redact` without breaking `c01`/`p01`. Only meaningful once scored on an expanded held-out set rather than `8` smoke fixtures. |
| **Track B (`v0.3.0-track-b`)** — Slot-Permuted SFT | Fine-tune `Qwen2.5-0.5B-Instruct` in BF16/FP32 on `20,000` four-quadrant slot-permuted synthetic examples with single-token abstention loss (`abstention_margin_lambda = 0.15`). | **Yes, only with a fresh eval split** | Directly targets the two defects seen in `v0.2.1` (over-abstention on `7/8` fixtures and Slot-A bias). Must declare synthetic template/teacher share $\kappa$ (Flyxion Theorem 11.4 & 18.3) and test on a fresh partition untouched by generator templates (Hypothesis 20.7). |
| **Track C (`v0.3.0-track-c`)** — Post-SFT PTQ (`INT8` / `W4`) | Apply post-training `INT8` or `W4` quantization to the Track B checkpoint while keeping `model.embed_tokens` and `lm_head` unquantized. | **Yes, conditional on Track B** | Low compute cost and tests the cleanest engineering question in the stack: whether widening single-token logit margins in Track B absorbs rounding shock without QAT. |
| **Track D (`v0.3.0-track-d`)** — Ternary `1.58-bit` STE QAT + KL Distillation | Train with Straight-Through Estimator `{-1, 0, +1}` fake-quantization and FP32 teacher KL distillation. | **Skip unless targeting `bitnet.cpp` fused kernels** | In `v0.2.1`, unfused ternary took `10,699 ms` across 8 fixtures (almost identical to FP32's `11,259 ms` and nearly `3x` slower than dynamic INT8's `3,714 ms`). Without a fused SIMD kernel ready to satisfy Gate `D5 <= 250 ms`, Track D burns the highest training budget to chase a runtime bottleneck it cannot yet collect. |

---

## 3. Why a Silly Colored-Pencil Experiment Matters for Witness Literature

On the surface, running `3x3` retinal cone matrices and SHA-256 JSONL receipts on a pack of unlabeled kids' pencils (`EAN 3270220022503`) is pure deadpan comedy. Underneath, it reproduces—on a harmless, inspectable tabletop object—four failure modes that routinely damage testimony, documentation, and human-rights witness archives:

1. **Never silently renumbering gaps in the primary record (`slot 11`):** Witness logs, detention intake sheets, incident chronologies, and field notebooks routinely contain skipped numbers, torn corners, illegible dates, and out-of-order entries. When an ingestion script silently renumbers `10, 12, 13` into `10, 11, 12` to make an array tidy, every downstream cross-reference to the physical page shifts by one—producing silent misattribution (`Brown` read as `Black`) with no error thrown. Treating `slot` as an immutable explicit key keeps the gap visible as evidence rather than erasing it.
2. **Refusing to invent institutional labels where none exist (`unlisted_assortment`):** Automated pipelines often hallucinate or backfill "official" categories when a source leaves a field blank. Checking BIC's product and distributor sheets confirmed that the manufacturer prints no shade names at all. Recording `bic_official_name: "unlisted_assortment"` instead of filling in a plausible-sounding name mirrors the witness-literature discipline of keeping `UNESTABLISHED` and `CONFLICT_UNRESOLVED` distinct from verified fact (Flyxion Chapter 12, Definition 12.3).
3. **Separating observer perception from instrument artifacts:** A witness's tentative description (`"orange?"`, `"Indigo ?"`, `"lavender purplish?"`) is a legitimate primary observation under a stated vantage point, whereas a phone camera's white balance over glossy resin barrels is an uncalibrated background transform $\mathsf{K}$. Keeping raw observer text (`raw_token` / `user_label`) side by side with derived estimates (`hex_guesstimate`, `status: "glossy_photo_guesstimate"`) prevents later readers from mistaking a camera artifact for either the witness's claim or physical ground truth (Flyxion Theorem 12.5).
4. **Separating integrity hashing from truth:** A valid SHA-256 digest over a JSONL line proves only that the recorded bytes were not altered after logging. Just as a clean digest on `index.html` does not turn a glossy-photo hex guesstimate into calibrated colorimetry, a hash-pinned transcript in a witness archive proves chain of custody after intake, never that the underlying statement is accurate or complete.

---

## 4. Deterministic Manifest Receipt

```json
{"date":"2026-12-21","hoeffding_k_delta_005_eta_005":3506,"hoeffding_k_delta_010_eta_005":877,"pencil_ean":"3270220022503","pencil_sku":"83256611","preprint":"tropicolors-competing-registries-preprint-v6.md","promotion_margin_milli":50,"single_flip_p1_milli_step":125,"sparse_slots":[1,2,3,4,5,6,7,8,9,10,12,13],"switchboard_v021_fixtures":8}
```

* **SHA-256 (canonical sorted JSON):** `0fce1060bbad814013738c989adeaaa0e0b3265c66a6da5292c17c6fa6cad611`

---

## 5. Provenance Note

* **Triggering Prompt (verbatim):** `Give me a v 6 preprint noting what a phase 2.2 experiment would look like and if Phase A-D are worth doing and why our little color pencil experiment matters in regards to witness literature`
* Sources Referenced: Uploaded switchboard-bench Track A–D specs (v0.3.0-track-a through v0.3.0-track-d), Phase2.1.md (v0.2.1, commit ddae713), Cross-Compatibility-Spine.md (1e4a559), Flyxion's The Distributed Conditions of Intelligence (December 2026, Chapters 1, 2, 11, 12, 18, 20, and 21), and the project's BIC Kids Tropicolors 2 JSONL registry (v1–v5).

