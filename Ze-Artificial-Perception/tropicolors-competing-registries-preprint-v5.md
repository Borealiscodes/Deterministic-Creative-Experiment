# Competing Registries Over Twelve Unlabeled Colored Pencils (Preprint v5)

**Subtitle:** Why Preserving the Skipped Handwritten Slot `11` in JSONL Matters: Explicit Identifiers vs. Positional Indexing, Provenance Fidelity, and Human-Readable Ledgers  
**Date:** December 21, 2026  
**Archive Target:** `Ze-Artificial-Perception/tropicolors-competing-registries-preprint-v5.md`  
**Subject Artifact:** BIC Kids Tropicolors 2 (12 wood-free resin pencils, EAN `3270220022503`, SKU `83256611`)  
**Foil Manuscript:** Flyxion, *The Distributed Conditions of Intelligence* (December 2026)  

---

## Abstract

In the original handwritten notebook tally of 12 unlabeled BIC Kids Tropicolors 2 pencils, the observer numbered entries `1` through `10`, skipped `11`, and labeled the final two pencils `12. Brown` and `13. Black`. Rather than renumbering `12` and `13` to `11` and `12`, the project's JSONL registry, `index.html` studio (`PENCILS`), and `tests/test_studio.py` verification suite stored `slot` as an explicit field decoupled from dense array index `idx` in `0..11`. What began as a minor laugh about a human numbering slip turns out to illustrate a core engineering and provenance principle: **dense positional indexing conflates storage order with source identity**, whereas self-describing key-value records preserve source fidelity, prevent silent off-by-one corruption, isolate downstream consumers (such as WebAudio pentatonic scale indexing) from human numbering quirks, and keep audit receipts verifiable against the physical notebook page.

---

## 1. The Concrete Observation: Two Coordinate Systems Over Twelve Sticks

Let $X$ be the finite set of $|X| = 12$ physical resin-sheathed pencils photographed alongside the lined notebook page. Two distinct maps assign integers to $X$:

1. **The handwritten source identifier map** $s : X \to \mathbb{N}$, recorded directly from the notebook:
   $$s(X) = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13\}, \qquad 11 \notin s(X).$$
2. **The dense runtime storage index** $i : X \to \{0, 1, \dots, 11\}$, assigned by iterating over the JSONL lines or the `PENCILS` array in order.

For the first ten pencils, the affine relation $s(x) - i(x) = 1$ holds everywhere. Across the skipped label `11`, that offset jumps by $+1$ to $s(x) - i(x) = 2$ for `Brown` (`slot = 12`, `idx = 10`) and `Black` (`slot = 13`, `idx = 11`).

| Runtime `idx` | Handwritten `slot` | User label | Offset `slot - idx` | `PENCILS[slot - 1]` behavior |
| ---: | ---: | :--- | ---: | :--- |
| `0` | `1` | `red (crop)` | `+1` | Returns `slot 1` |
| `1` | `2` | `orange?` | `+1` | Returns `slot 2` |
| `2` | `3` | `yellow` | `+1` | Returns `slot 3` |
| `3` | `4` | `green (light)` | `+1` | Returns `slot 4` |
| `4` | `5` | `green (dark)` | `+1` | Returns `slot 5` |
| `5` | `6` | `blue (light)` | `+1` | Returns `slot 6` |
| `6` | `7` | `blue (dark)` | `+1` | Returns `slot 7` |
| `7` | `8` | `Indigo ?` | `+1` | Returns `slot 8` |
| `8` | `9` | `lavender purplish?` | `+1` | Returns `slot 9` |
| `9` | `10` | `pink` | `+1` | Returns `slot 10` |
| `10` | `12` | `Brown` | `+2` | **Wrong item:** reads `slot 13` (`Black`) |
| `11` | `13` | `Black` | `+2` | **Out of bounds:** `undefined` / `IndexError` |

The failure at `idx = 10` is worse than the crash at `idx = 11`. A naive lookup `PENCILS[slot - 1]` for `slot = 13` throws an obvious bounds error (`undefined` in JavaScript or `IndexError` in Python), whereas `PENCILS[12 - 1]` silently returns `Black` when the caller asked for `Brown`—a silent misattribution with no exception raised.

---

## 2. Why This Actually Matters (Beyond the Joke)

### 2.1 Source Fidelity Without Silent Normalization

In the framework of Flyxion's *The Distributed Conditions of Intelligence* (December 2026), the notebook page belongs to source $S$, while normalization scripts belong to background $\mathsf{K}$ (Chapter 1, Definition 1.1; Chapter 11, Modeling Assumption 11.6). Silently renumbering handwritten `12. Brown` and `13. Black` to `11` and `12` during ingestion mutates the source record inside $\mathsf{K}$ so that later human inspection of the photograph no longer matches the digital table.

Under Chapter 12 (Definition 12.1 and Definition 12.3), a digital registry claiming to transcribe $S$ is faithful only if it reports what $S$ actually wrote. Preserving `slot: 12` and `slot: 13` while leaving `11` absent keeps the digital object aligned with the ink on paper—including the real human trace of someone returning to drawing tools after months away.

### 2.2 Explicit Keys Are Injective Maps; Dense Offsets Are Fragile Assumptions

By Theorem 2.2 (Factorization) of Flyxion's manuscript, a description $\pi : X \to Z$ supports a downstream question $Q : X \to W$ if and only if $\pi(x) = \pi(x') \implies Q(x) = Q(x')$. Storing `slot` explicitly inside every self-contained JSONL line makes each line a complete tuple `(slot, user_label, barrel_stamp, bic_official_name, hex_estimate, status)`. Reordering lines, filtering to only the WCAG 2.2 AAA subset (`[5, 7, 8, 12, 13]` on `daylight`), or streaming one record at a time preserves every item's identity without depending on surrounding line numbers.

By contrast, CSV files without an explicit ID column or positional JSON arrays encode identity implicitly via row offset. Filtering `daylight` down to its five AAA-passing pencils would immediately rewrite `Brown` and `Black` into rows `4` and `5`, breaking cross-references to the notebook, earlier preprints (`v1`–`v4`), and barrel-stamp notes.

### 2.3 Clean Separation Between Source Identity and Subsystem Indexing

Keeping `slot` and `idx` separate lets each subsystem use the coordinate system its own math requires:

* **Provenance & human audit layer (`slot`):** Uses the sparse observer identifier `{1..10, 12, 13}` so every printout, badge (`#12`, `#13`), and SHA-256 JSONL receipt points straight back to the notebook photo.
* **Acoustic layer (`idx`):** `playPentatonicChime(idx, passAll)` indexes the 12-note array `YO_SCALE_HZ` with the dense loop index `0..11`. Skipping handwritten `11` does not leave a dead pitch or trigger `NaN` frequency math because pitch order depends on cardinality (`12` notes), not on sparse human numbering.
* **Verification layer (`tests/test_studio.py`):** Asserts explicit membership against `EXPECTED_PENCILS` rather than assuming `range(1, 13)`, distinguishing "12 physical pencils exist" from "the human numbered them without skipping a digit."

### 2.4 Neurodivergent & Human-Factors Ergonomics

For a human-in-the-loop creative workflow—especially when easing back into physical tools with low friction—forcing manual renumbering on paper punishes ordinary attention skips after the fact. Schema design that absorbs non-contiguous human numbering (`10 -> 12`) without scolding the user or corrupting records treats human variability as a normal input property rather than a data-entry failure.

### 2.5 Provenance Stability Under Withdrawal and Filtering

Under Chapter 11 (Theorem 11.3, Withdrawal Propagation), removing one item from a registry should affect only items derived from that item. When identifiers are immutable explicit keys (`slot`), withdrawing or filtering out failing mid-tone pencils (`1, 2, 4, 6, 9, 10`) leaves the keys of surviving pencils (`3, 5, 7, 8, 12, 13`) invariant. Positional IDs violate that stability on every deletion.

---

## 3. Recommended Guardrail for `tests/test_studio.py`

To make this invariant explicit in the test suite without rewriting the schema:

```python
def test_sparse_slot_ids_decoupled_from_dense_index(self):
    slots = [s for s, _, _ in EXPECTED_PENCILS]
    self.assertEqual(len(slots), 12)
    self.assertEqual(len(set(slots)), 12)
    self.assertNotIn(11, slots)
    self.assertEqual(slots[-2:], [12, 13])
```

---

## 4. Deterministic Coordinate-Mapping Receipt

Canonical compact JSONL mapping dense `idx` (`0..11`) to sparse `slot` (`1..10, 12, 13`):

```jsonl
{"slot":1,"idx":0,"offset_slot_minus_idx":1}
{"slot":2,"idx":1,"offset_slot_minus_idx":1}
{"slot":3,"idx":2,"offset_slot_minus_idx":1}
{"slot":4,"idx":3,"offset_slot_minus_idx":1}
{"slot":5,"idx":4,"offset_slot_minus_idx":1}
{"slot":6,"idx":5,"offset_slot_minus_idx":1}
{"slot":7,"idx":6,"offset_slot_minus_idx":1}
{"slot":8,"idx":7,"offset_slot_minus_idx":1}
{"slot":9,"idx":8,"offset_slot_minus_idx":1}
{"slot":10,"idx":9,"offset_slot_minus_idx":1}
{"slot":12,"idx":10,"offset_slot_minus_idx":2}
{"slot":13,"idx":11,"offset_slot_minus_idx":2}
```

* **SHA-256 (`idx`/`slot` mapping JSONL):** `630905356917d03b8799b0138540da6080564d6d61e4aa636901e41fa3172644`

---

## 5. Prompt & Source Provenance Note

* **Triggering Prompt (verbatim):** `Can we do preprint 5 on why that is actually important`
* **Prior Context Prompt (verbatim):** `So skipping slot 11 didn't break the code because the jsonl lol?`
* **External Web Queries Executed for v5:** None (`0`). All claims derive from the project's established notebook tally, JSONL registry, `index.html`, `tests/test_studio.py`, and Flyxion's *The Distributed Conditions of Intelligence* (December 2026).
