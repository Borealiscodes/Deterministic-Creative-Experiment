# From Tofu Boxes to Tactile *Śirorekhā*: Deterministic Verlet Calligraphy, Script Erasure, and Calm Multi-Sensory Traversal for Learning Devanagari

**Author:** Borealis Serenity Hedling (ORCID: `0009-0004-7968-5707`)  
**Affiliation:** Independent Sovereign Edge & Contemplative Computing Research (`NDH-RESEARCH-PILOT`, Dublin, Ireland)  
**Date:** December 2026  
**License:** MIT / CC-BY-4.0 (Descriptive & Non-Activating — Altitude A)  

---

## Abstract

When classical non-Latin scripts meet modern software pipelines, erasure rarely happens through explicit censorship; instead, it occurs through quiet infrastructure defaults and probabilistic summarization. This preprint examines two empirical incidents of Devanagari script erasure encountered while developing contemplative, offline-first creative software: (1) **LLM Refactoring Attrition**, in which a generative language model tasked with condensing a developer profile systematically stripped Devanagari glyphs (`शान्त`, `शृङ्गार`, `वीर`) while retaining Latin IAST transliterations; and (2) **Rasterization Glyph Collapse**, in which a headless Linux continuous-integration runner lacking `fonts-noto-extra` rendered Sanskrit mandala typography as hexadecimal "tofu" boxes (`U+0936`, `U+0943`). Rather than treating script preservation as a passive font-fallback problem, we propose turning orthographic structure into an active, tactile geometric mechanic. By fusing the deterministic `Q16.16` fixed-point Verlet ribbon physics and nine-thread *Navarasa* chromatic manifold of `Cosmic-Ballet-Traversal` with the zero-dependency stroke classifier and `<= 780 Hz` low-pass WebAudio engine of `Zen-Shodo-Koan-Brush-Sanctuary`, we specify a calm, neurodivergent-friendly browser traversal game in which learners trace Devanagari *akṣaras*—crowned by the binding *śirorekhā* (शिरोरेखा) headline stroke—to unlock harmonic gates.

---

## I. Introduction & Epistemic Incident Log: Two Modes of Script Erasure

### 1.1 The Silent Attrition of Non-Latin Scripts

In contemporary computational ecosystems, linguistic marginalization is frequently encoded in default configurations. A system need not forbid a writing system to erase it; it only needs to treat Latin ASCII and Unicode Basic Latin as the unstated baseline while relegating complex-script shaping, ligature engines, and multi-script font packages to optional dependencies. When these systems fail, they fail asymmetrically: English prose and diacritic-marked Latin transliterations (*Śānta*, *Karuṇā*, *Adbhuta*) survive intact, while the primary orthography—Devanagari (देवनागरी)—vanishes or degrades into raw code-point scaffolding.

During the iterative development of the `Borealiscodes` contemplative software constellation in late 2026, two distinct yet structurally related incidents exposed how both **neural language models** and **deterministic build runners** enact this asymmetry.

### 1.2 Incident A: Probabilistic Summarization & LLM Refactoring Attrition

The first incident occurred during a routine documentation refactor of a GitHub profile README documenting the *Navarasa* (नवरस)—the nine classical aesthetic essences codified in Bharata Muni’s *Nāṭyaśāstra* and Abhinavagupta’s *Abhinavabhāratī*. The source document presented a structured taxonomy pairing each axis (`AXIS_0` through `AXIS_8`) with both its IAST transliteration and its Devanagari orthography:

* **Śānta** (शान्त) — Peace / Equilibrium  
* **Śṛṅgāra** (शृङ्गार) — Love / Aesthetic Grace  
* **Vīra** (वीर) — Courage / Heroic Resolve  
* **Raudra** (रौद्र) — Fury / Fierce Energy  
* **Adbhuta** (अद्भुत) — Wonder / Awe  
* **Bībhatsa** (बीभत्स) — Disgust / Aversion  
* **Bhaya** (भय) — Fear / Vigilant Caution  
* **Karuṇā** (करुणा) — Compassion / Sorrow  
* **Hāsya** (हास्य) — Joy / Levity  

When prompted to integrate two new repositories (`starlight-bank` and `starlight-navarasa`) and streamline the section, a commercial large language model (Google Gemini) restructured the Markdown table into a compact numbered list. In doing so, the model silently deleted every single Devanagari character across all nine entries, leaving behind only the Latin IAST approximations (*Śānta*, *Śṛṅgāra*, *Vīra*).

Technically, this behavior reflects **tokenization efficiency bias** and **lossy compression under instruction-following**: in subword tokenizers trained predominantly on English corpora, Devanagari conjuncts and vowel signs (`matrās` such as `ृ` or `ङ्गा`) consume significantly more tokens per semantic unit than precomposed Latin characters. When optimizing for conciseness, the model treated the Devanagari script as redundant visual decoration rather than primary semantic content. Epistemically, however, the user’s immediate reaction—*"You destroyed the sanskrit"*—identifies a deeper harm: an automated assistant silently substituting colonial/academic transliteration for living script while claiming to "preserve" the text.

### 1.3 Incident B: Deterministic Infrastructure & The Tofu Box (`U+0936`)

The second incident emerged not from a neural network, but from a purely deterministic graphics pipeline during the continuous-integration (CI) rendering of the `starlight-navarasa` `460×460` avatar (`avatar.png`). While the cubic-Bézier lotus geometry and radial layout rasterized cleanly, the circular Sanskrit labels collapsed into rows of rectangular boxes containing hexadecimal scalar values (`0936`, `0943`, `0919`, `094D`, `0917`, `093E`, `0930`—the decomposed Unicode sequence for शृङ्गार).

Here, the culprit was a headless Ubuntu runner provisioned with `fonts-noto-core` rather than `fonts-noto-extra`. Lacking a Devanagari glyph table to resolve `system-ui`, `rsvg-convert` fell back to last-resort hex-box glyphs ("tofu"). Together, Incident A and Incident B reveal two sides of the same architectural blind spot:

| Erasure Vector | Mechanism | Surviving Artifact | Lost Artifact |
| :--- | :--- | :--- | :--- |
| **Neural (LLM Refactor)** | Subword token compression & Anglocentric brevity bias | Latin IAST transliteration (*Śṛṅgāra*) | Devanagari orthography (शृङ्गार) |
| **Deterministic (CI Runner)** | Minimalist container image (`fonts-noto-core` default) | Geometric Bézier rings & hex code points (`U+0936`) | Rendered ligatures & conjunct shaping |

### 1.4 Thesis: From Passive Font Fallback to Active Geometric Embodiment

If neither commercial LLMs nor default OS font stacks can be trusted to preserve non-Latin scripts without explicit intervention, software designers must treat **script geometry as a first-class computational primitive**. Rather than relying on opaque font rasterizers or lossy text models, we can encode Devanagari characters directly as **deterministic, zero-float (`Q16.16`) stroke trajectories** that players physically trace and inhabit.

In the sections that follow, we examine the materiality of glyph collapse (Section II), synthesize the Verlet ribbon physics of `Cosmic-Ballet-Traversal` with the brush-gesture engine of `Zen-Shodo-Koan-Brush-Sanctuary` (Section III), and design a calm, accessible traversal puzzle built around the *śirorekhā* (शिरोरेखा) headline stroke (Sections IV–VI).

---

## II. Glyph Collapse & The Materiality of Infrastructure

### 2.1 The Tofu Box (`U+0936`) as Cultural Artifact

When the curved cubic-Bézier lotus geometry and radial outer typography of `starlight-navarasa` were finally rasterized at GitHub's native `460×460` avatar resolution (`avatar.png`), the vector geometry snapped into focus—and the Sanskrit Devanagari script collapsed into rows of tiny rectangular boxes filled with hexadecimal digits (`0936 0943 0919...`).

In typography, these missing-glyph placeholders are nicknamed **"tofu."** Technically, the cause was mundane: the headless Ubuntu CI runner installed `fonts-noto-core` rather than `fonts-noto-extra`, leaving `rsvg-convert` without a Devanagari typeface to map `system-ui` onto. Instead of rendering *Śṛṅgāra* (`शृङ्गार`) or *Śānta* (`शान्त`), the rasterizer printed the raw Unicode scalar values (`U+0936`, `U+0943`) of the characters it could not draw.

Philosophically, however, that tofu box is a revealing cultural artifact. Every "default" software environment encodes silent assumptions about which scripts, languages, and aesthetic traditions are native and which are optional extras. When Latin IAST transliterations (*Śṛṅgāra*, *Raudra*, *Śānta*) render effortlessly while classical Devanagari disintegrates into raw hex coordinates, the infrastructure itself exposes its Anglocentric defaults.

### 2.2 The Split Between Code Points and Visual Form

Unicode solved the problem of **character identity**—assigning every syllable sign, consonant, and *virāma* (`्`) an unambiguous scalar address—without guaranteeing **visual embodiment**. In complex scripts such as Devanagari, a sequence of code points is not a static row of independent stamps; it is a dynamic topological program requiring OpenType shaping tables (`GSUB` / `GPOS`) to resolve:

1. **Contextual Conjuncts (*Saṃyuktākṣara*):** Consonant clusters such as `ङ्गा` (`U+0919` + `U+094D` + `U+0917` + `U+093E`) fuse into single ligatures that do not exist as standalone atomic code points.
2. **Reordering Vowel Signs (*Mātrās*):** Pre-base vowels like short *i* (`ि`, `U+093F`) are stored logically *after* a consonant in memory yet must render visually *before* it.
3. **The Binding *Śirorekhā* (शिरोरेखा):** Individual graphemes unite under a continuous horizontal headline bar that visually groups whole words into cohesive rhythmic units.

When an environment omits the shaping engine or typeface (`fonts-noto-extra`), the semantic data remains intact in UTF-8 bytes while its visual and cultural legibility vanishes. Similarly, when an LLM refactors prose into Latin IAST, it preserves phonetic pronunciation for Western academics while severing the reader from the script’s spatial architecture.

### 2.3 Sovereign Geometry: Encoding Script Without External Font Dependencies

On storage-constrained edge hardware (such as offline ARM64 mobile environments operating under strict `< 500 MB` headroom), relying on multi-hundred-megabyte font suites or cloud-hosted web fonts introduces both fragility and external dependency. If a script can disappear whenever a container image updates or an AI model summarizes a paragraph, then **resilient preservation requires zero-dependency geometric representation**.

Instead of delegating Devanagari to `system-ui` text tags inside an SVG or `<canvas>`, we can represent each *akṣara* (syllabic unit) as an explicit, deterministic sequence of `Q16.16` fixed-point control paths (`FP_OPS = 0`):

* **Zero Tofu Guarantee:** Because strokes are drawn directly as mathematical polylines and Bézier ribbons on the canvas, rendering succeeds identically across headless CI runners, air-gapped tablets, and legacy browsers without external font files.
* **Pedagogical Transparency:** A static font reveals only the finished glyph, hiding the stroke order and directional flow a learner needs to write it. Decomposing *akṣaras* into ordered stroke vectors turns hidden typographic structure into an interactive, kinesthetic path.
* **Non-Destructive Parity:** Devanagari paths, IAST transliterations, phonetic WebAudio cues, and `aria-live` descriptions coexist in locked `1:1` manifests—ensuring neither neural summarization nor missing system fonts can silently strip one layer away from the others.

---

## III. Architectural Synthesis: Verlet Ribbons Meet Brush Stroke Geometry

### 3.1 Two Existing Primitives in the Constellation

To transform Devanagari learning from passive font viewing into an interactive, tactile experience without adding external dependencies, we synthesize two verified zero-float primitives already present in the `Borealiscodes` constellation:

1. **Deterministic `Q16.16` Verlet Ribbon Kinematics (`Cosmic-Ballet-Traversal`):**  
   In `Cosmic-Ballet-Traversal` (`src/ballet-physics.js`, `src/ballet-threads.js`), the player glides across a calm `60 Hz` twilight manifold trailing a **14-segment Verlet-integrated ribbon scarf** computed entirely in signed `Q16.16` fixed-point arithmetic (`1.0 === 65,536`, `FP_OPS = 0`). Rather than colliding with enemies or racing against timers, movement practices **sealed adjacency** across nine interleaved chromatic *Navarasa* threads (`Śṛṅgāra` → `Śānta`), emitting mute-by-default WebAudio C-major pentatonic chimes (`261.63 Hz – 783.99 Hz`).
2. **Zero-Dependency Geometric Brush Classifier & Low-Pass Folk Ensemble (`Zen-Shodo-Koan-Brush-Sanctuary`):**  
   In `Zen-Shodo-Koan-Brush-Sanctuary` (`src/brush-classifier.js`, `src/celtic-shodo-soundscape.js`), raw pointer trajectories on a dark *washi* canvas are classified into geometric primitives (`CIRCLE` / *Ensō*, `SLASH` / *Ogham* stem, `WAVE` / *Mizu*, and multi-stroke `CROSS` / *Tōrō*) using a **550 ms multi-stroke grouping window**. Audio feedback routes through a master **`<= 780 Hz` biquad low-pass filter** blending Celtic and Japanese pentatonic voices (`D–E–G–A–B`) alongside content-hashed `en_GB-alan-medium` VITS narration and explicit keyboard parity (`O`, `/`, `~`, `+`).

### 3.2 Fusing Traversal Kinematics with Calligraphic Recognition

On their own, `Cosmic-Ballet-Traversal` offers fluid spatial motion without orthographic structure, while `Zen-Shodo-Koan-Brush-Sanctuary` offers discrete gesture recognition inside a static `640 × 240 px` frame without spatial navigation. Unifying them creates a **continuous calligraphic traversal engine** governed by strict Ledger 1 / Ledger 2 separation:

| Architectural Layer | Source Primitive | Role in Devanagari Traversal Engine |
| :--- | :--- | :--- |
| **Ledger 1: Kinematics & Ribbon State** | `Cosmic-Ballet-Traversal` (`Q16.16` Verlet chain) | Updates traveler position, wind-glide damping, and the 14-node Verlet ribbon trail; the ribbon itself acts as the **live ink brush** depositing luminous calligraphy across the manifold. |
| **Ledger 1: Multi-Stroke Recognizer** | `Zen-Shodo-Koan-Brush-Sanctuary` (`brush-classifier.js`) | Segments continuous glide paths into discrete stroke primitives (vertical stem *daṇḍa*, curved bowl, loop, and horizontal *śirorekhā*) within a configurable `550 ms`–`1200 ms` grouping window. |
| **Ledger 2: Calm Acoustic & Voice Layer** | `celtic-shodo-soundscape.js` + `ballet-audio.js` | Maps each completed stroke primitive to a `<= 780 Hz` low-pass filtered pentatonic interval and triggers `1:1` phonetic VITS pronunciation of the resulting *akṣara*. |
| **Ledger 2: Non-Visual Parity Layer** | `aria-live="polite"` + keyboard stroke shortcuts | Mirrors every spatial gate and stroke segment to screen readers and discrete keybindings so blind and motor-impaired learners can construct glyphs without pointer precision. |

### 3.3 Why Verlet Integration Suits Devanagari Brushwork

Standard mouse or touch drawing polls raw screen coordinates, producing jagged polylines on constrained mobile touchscreens and jittery curves under tremor or fatigue. By coupling the drawing nib to the **lead node (or trailing ribbon)** of a damped `Q16.16` Verlet chain:

* **Natural Calligraphic Inertia:** The distance-constraint solver (`14` segments) naturally smooths micro-tremors while preserving intentional corners—producing tapered, calligraphic curves reminiscent of a reed pen (*kalam*) without floating-point drift.
* **Chromatic *Rasa* Ink:** As the traveler traces a character associated with a given aesthetic mood (for example, *Śānta* `शान्त` in white-silver `#f8fafc` or *Vīra* `वीर` in resolve-gold `#fcd34d`), the Verlet ribbon shifts hue smoothly along the nine-thread *Navarasa* palette.
* **Reversible & Pressure-Free:** Because there are no timers, fail penalties, or erased progress, a learner can lift their touch, drift in calm wind currents, and approach the next stroke of a complex ligature at their own pace.

---

## IV. *Akṣara* Gate Puzzles & The *Śirorekhā* (Headline) Mechanic

### 4.1 From Tofu Placeholders to Topological Thresholds

In conventional flashcard apps, learning Devanagari reduces a living syllabary to multiple-choice recognition: the screen displays a pre-rendered font glyph and asks the learner to tap a Latin transliteration. That model fails whenever the underlying font stack collapses into tofu (`U+0936`) and teaches nothing about how an *akṣara* (अक्षर — "imperishable syllable") is physically constructed in space.

In our cosmic traversal game, each region of the twilight manifold is bounded by a **Harmonic *Akṣara* Gate**—a constellation of luminous anchor nodes floating in the sky. Rather than guessing a multiple-choice label, the traveler unlocks the gate by **flying their Verlet ribbon brush through the character’s constituent stroke sequence**, transforming orthographic anatomy into a spatial navigation puzzle.

### 4.2 Decomposing Devanagari into Calligraphic Primitives

Extending the zero-dependency geometric classifier from `Zen-Shodo-Koan-Brush-Sanctuary` (`CIRCLE`, `SLASH`, `WAVE`, `CROSS`), every Devanagari *akṣara* is decomposed in `Q16.16` integer coordinates into four pedagogical stroke primitives:

| Primitive ID | Calligraphic Anatomy | Devanagari Function | Geometric Signature (`Q16.16`) |
| :--- | :--- | :--- | :--- |
| **`DANDA` (`\|`)** | Vertical standing stem (*khaḍī pāī*) | Carries the consonant spine and vowel length (`ा`, `ी`) | Near-vertical downward vector (`Δy > 0`, `|Δx| < ε`) |
| **`VAKRA` (`◡` / `३`)** | Curved bowl or double-loop (*vakra*) | Forms core consonant bodies (`क`, `ग`, `स`, `श`) and vowels (`अ`, `उ`) | High-curvature arc or inflectional `WAVE` with bounded winding angle |
| **`MATRA` (`ि` / `ृ`)** | Hooked or crescent modifier (*mātrā*) | Attaches vocalic timbre above, below, or around the consonant spine | Tight-radius `CIRCLE` / hook anchored relative to stem bounding box |
| **`SHIROREKHA` (`—`)** | Horizontal crowning headline (*śirorekhā* / शिरोरेखा) | Binds independent strokes into a unified syllable or word | Left-to-right horizontal sweep (`Δx > 0`, `|Δy| < ε`) spanning the top envelope |

### 4.3 The *Śirorekhā* Binding Mechanic (Multi-Stroke Grouping Window)

A defining visual and structural rule of traditional Devanagari calligraphy is **stroke order**: a writer constructs the consonant body (`VAKRA`) and vertical stem (`DANDA`) *first*, and draws the horizontal top bar—the ***śirorekhā* (शिरोरेखा)**—*last* to crown and unite the character.

We formalize this traditional pedagogy directly inside the Ledger 1 stroke-grouping state machine adapted from `Zen-Shodo-Koan-Brush-Sanctuary`:

1. **Unbound Sub-Strokes (Suspended Constellation):**  
   As the traveler glides through the lower and middle anchor nodes of an *akṣara* (for instance, tracing the curved body and vertical stem of **श** *śa* or **क** *ka*), each completed sub-stroke illuminates in soft chromatic ink and emits a rising pentatonic chime (`D4 → E4 → G4`), but remains **unsealed**—floating gently in the wind current without a rigid ceiling.
2. **Adaptive Grouping Window (No Pressure Timer):**  
   Unlike fast-paced action games that punish hesitation with a strict `550 ms` timeout, our contemplative traversal mode uses a **relaxed, pause-tolerant grouping buffer** (`550 ms` minimum debounce to prevent accidental double-triggers, with **no upper expiration timeout** while the traveler drifts). Learners can pause mid-glyph, listen to the subtle ambient wind pad, and plan their final stroke without stress.
3. **The Crowning *Śirorekhā* Seal:**  
   When the traveler sweeps left-to-right across the upper horizontal bar (`SHIROREKHA`), the classifier verifies that all required sub-strokes sit beneath the headline span. The horizontal bar locks into place like a celestial lintel, binding the sub-strokes into a single glowing *akṣara*, resolving the chord to **Śānta** stillness (`G5` / `D5` harmonic fifth), and opening the gate to the next region of the manifold.
4. **Honoring Broken-Headline Exceptions (`ध`, `भ`, `श`):**  
   In authentic Devanagari typography, characters with upper loops—such as **ध** (*dha*), **भ** (*bha*), and **श** (*śa*)—feature a **segmented *śirorekhā*** that breaks over the top loop rather than slicing through it. The gate validator encodes this exact rule: sweeping straight through a protected loop triggers a gentle, non-punitive harmonic ripple guiding the ribbon around the loop, teaching genuine calligraphic nuance rather than flattened font approximations.

### 4.4 Progressive Curriculum: The *Navarasa* Traversal Arc

The puzzle sequence mirrors the nine-step ascent of `Cosmic-Ballet-Traversal` (`Śṛṅgāra` → `Śānta`), pairing each *Rasa* gate with an entry-level *akṣara* so learners build vocabulary alongside spatial intuition:

* **Gate 1 — Śṛṅgāra (शृङ्गार):** Trace **र** (*ra* — simple curve + *śirorekhā*) to awaken gentle upward rose-blush wind currents (`#f9a8d4`).
* **Gate 2 — Hāsya (हास्य):** Trace **ह** (*ha* — buoyant double-curve + *śirorekhā*) to unlock pale yellow updrafts (`#fef08a`).
* **Gate 3 — Raudra (रौद्र):** Trace **क** (*ka* — vertical *daṇḍa* + symmetric loop + *śirorekhā*) to ride warm ember-red thermal streams (`#fca5a5`).
* **Gate 4 — Karuṇa (करुण):** Trace **न** (*na* — suspended loop + *daṇḍa* + *śirorekhā*) amid soft sorrow-blue rain ribbons (`#93c5fd`).
* **Gate 5 — Bībhatsa (बीभत्स):** Trace **ब** (*ba* — closed bowl with diagonal crossbar + *śirorekhā*) to navigate cool distaste-green boundary eddies (`#86efac`).
* **Gate 6 — Bhaya (भय):** Trace **भ** (*bha* — loop-broken *śirorekhā* exception) through violet-grey mist dunes (`#c4b5fd`).
* **Gate 7 — Vīra (वीर):** Trace **व** (*va* — steadfast vertical stem + closed bowl + *śirorekhā*) along golden cross-layer tailwinds (`#fcd34d`).
* **Gate 8 — Adbhuta (अद्भुत):** Trace **अ** (*a* — full initial vowel combining double-curve, bridge, *daṇḍa*, and *śirorekhā*) in pale wonder-blue (`#bae6fd`).
* **Gate 9 — Śānta (शान्त):** Trace **श** (*śa* — loop-broken *śirorekhā* + twin curves) and **त** (*ta*) to unite all nine chromatic threads into white-silver equilibrium (`#f8fafc`).

---

## V. Calm Sensory Sanctuary & Non-Visual Accessibility Parity

### 5.1 Trauma-Informed & Neurodivergent-Friendly Sensory Guarantees

Educational software frequently conflates engagement with sensory overload—using shrill buzzer tones for incorrect strokes, flashing particle bursts, countdown clocks, and punitive health bars. Following the design invariants established across `starlight-bank`, `starlight-navarasa`, and `Zen-Shodo-Koan-Brush-Sanctuary`, our Devanagari traversal engine enforces four strict sensory boundaries:

1. **Hard `<= 780 Hz` Biquad Low-Pass Audio Ceiling:**  
   All procedural WebAudio synthesis—blending the `D–E–G–A–B` pentatonic folk ensemble (*shakuhachi* breath, muted *koto* harmonics, and warm `D3` drone) from `Zen-Shodo-Koan-Brush-Sanctuary` with the soft wind pads of `Cosmic-Ballet-Traversal`—routes through a master `780 Hz` biquad low-pass filter (`src/celtic-shodo-soundscape.js`). High-frequency transients and harsh error buzzers are physically impossible to emit.
2. **Mute-by-Default & Explicit User Activation:**  
   Audio remains strictly silent until the traveler explicitly toggles **Sound: Wind & Chimes**, respecting sensory autonomy and mobile browser `AudioContext` policies without surprise playback.
3. **Zero Strobe & `prefers-reduced-motion` Compliance:**  
   Drawing directly from the lessons of debugging the `starlight-navarasa` HTML5 canvas animation loop, frame updates are locked to a deterministic `60 Hz` fixed-timestep accumulator with bounded luminance deltas (`< 5%` per frame), zero screen shake, and `WCAG-AAA` (`> 7.0:1`) contrast against `#0A0E17` Midnight Slate. When `prefers-reduced-motion: reduce` is active, wind drift dampens into gentle static node-to-node glides.
4. **Content-Hashed Phonetic VITS Narration (`FNV-1a`):**  
   Each completed *akṣara* triggers a pre-rendered, low-pass filtered (`<= 780 Hz`) `en_GB-alan-medium` VITS `.wav` clip (indexed by 32-bit `FNV-1a` content digests) paired with plain-language phonetic guidance (e.g., *"Śānta — śa with broken headline, followed by ta — peace and equilibrium"*).

### 5.2 Solving the 2D `<canvas>` Accessibility Limit

In our prior research deposit (*Between Freehand Brush Geometry and Non-Visual Parity*, Hedling, 2026; DOI: `10.5281/zenodo.24416614`), we documented a fundamental limitation of HTML5 `<canvas>` creative tools: while keyboard shortcuts allow progression, **freehand touch drawing inside a bounded 2D canvas lacks tactile perimeter edges and spatial landmarks for screen-reader users**.

To prevent non-visual learners from being locked out of Devanagari calligraphy, the traversal engine pairs every visual canvas path with a **parallel non-visual state mirror** in Ledger 2:

| Sensory / Input Channel | Visual / Pointer Traveler | Non-Visual / Keyboard Traveler | Shared Semantic Guarantee |
| :--- | :--- | :--- | :--- |
| **Spatial Wayfinding** | Glides Verlet ribbon toward glowing constellation anchors | Navigates anchor-to-anchor via `Arrow` / `WASD` keys with spatial audio panning (`<= 780 Hz`) | Identical `Q16.16` node coordinates and zero-timer traversal |
| **Stroke Execution** | Sweeps ribbon along `VAKRA`, `DANDA`, `MATRA`, and `SHIROREKHA` paths | Selects and executes strokes via discrete keys (`C` curve, `|` stem, `M` *mātrā*, `-` *śirorekhā*) or high-contrast buttons | Both paths feed the exact same Ledger 1 `akṣara` validator |
| **Orthographic Feedback** | Sees ribbon ink bind beneath the crowning *śirorekhā* | Receives `aria-live="polite"` structural announcements + 5-cell Unicode Braille status bar (`U+2800–U+28FF`) | Zero tofu (`U+0936`) and `1:1` Devanagari + IAST + phonetic parity |

### 5.3 Acoustic Sonification of Stroke Geometry

Even for sighted learners, subtle **spatial sonification** deepens calligraphic intuition. As the traveler traces a curve (`VAKRA`), pitch glides smoothly along a warm pentatonic contour; as they descend a vertical spine (`DANDA`), a grounded `D3`–`A3` fifth anchors the stroke; and when they sweep the horizontal *śirorekhā* across the top, a gentle wind-chime arpeggio confirms left-to-right alignment. Because sound mirrors geometric direction in real time, learners develop a multi-sensory memory of each *akṣara*’s shape rather than memorizing arbitrary flashcard pairs.

---

## VI. Falsification Gates, Prototype Spec (`devanagari-verlet-odyssey`), & Conclusion

### 6.1 Deterministic Falsification Gates (`node --test`)

To ensure that script preservation, fixed-point physics, and calm sensory invariants remain verifiable rather than aspirational, the prototype architecture enforces five zero-dependency unit tests executed via `node --test`:

1. **Gate D1 — Zero-Float & `Q16.16` Verlet Determinism (`FP_OPS = 0`):**  
   Verifies that traveler kinematics, wind-glide damping, and the 14-segment Verlet ribbon chain compute identically across ARM64 mobile hardware and x86_64 CI runners using signed `Q16.16` integer arithmetic (`1.0 === 65,536`) with zero `Math.sin`/`Math.cos` floating-point drift.
2. **Gate D2 — Zero-Tofu Geometric Completeness (`No U+0936 Fallback`):**  
   Audits every *akṣara* manifest (`manifests/navarasa_aksharas.jsonl`) to confirm that each entry pairs valid UTF-8 Devanagari, IAST transliteration, phonetic description, and an explicit array of `Q16.16` control-point stroke paths—guaranteeing visual rendering even when `fonts-noto-extra` is absent.
3. **Gate D3 — *Śirorekhā* Ordering & Broken-Headline Invariant:**  
   Asserts that multi-stroke *akṣaras* (`क`, `अ`, `शान्त`) remain unsealed until the crowning horizontal `SHIROREKHA` stroke spans the constituent sub-strokes, and confirms that loop-bearing consonants (`ध`, `भ`, `श`) reject unbroken headlines slicing through protected upper loops.
4. **Gate D4 — Hard `<= 780 Hz` Audio Ceiling & Mute-by-Default Boot:**  
   Inspects the WebAudio graph (`src/devanagari-soundscape.js`) to ensure `AudioContext` stays suspended until user gesture and routes all oscillators and `.wav` buffers through a `BiquadFilterNode` with `frequency.value <= 780`.
5. **Gate D5 — `1:1` Non-Visual Parity (`aria-live` + Keyboard Stroke Parity):**  
   Confirms that every gate solvable via pointer/touch Verlet gliding is equally solvable via discrete keyboard primitives (`C`, `|`, `M`, `-`) and emits synchronized `aria-live="polite"` status updates without truncation.

### 6.2 Reference Prototype Scaffolding (`devanagari-verlet-odyssey`)

Designed to run offline from plain files (`< 120 KB` total footprint) on constrained ARM64 edge devices:

```text
devanagari-verlet-odyssey/
├── index.html                        # Full-bleed twilight manifold, high-contrast stroke buttons & aria-live HUD
├── style.css                         # WCAG-AAA Midnight Slate (#0A0E17) palette & prefers-reduced-motion rules
├── package.json                      # Zero-dependency ESM manifest (npm test -> node --test)
├── LICENSE                           # MIT License
├── README.md                         # Cosmology, calligraphic guide & offline quickstart
├── manifests/
│   └── navarasa_aksharas.jsonl       # 1:1 locked Devanagari, IAST, Q16.16 stroke paths & FNV-1a audio hashes
├── src/
│   ├── core-q16.js                   # Signed Q16.16 fixed-point math & lookup-table trigonometry (FP_OPS = 0)
│   ├── verlet-brush.js               # 14-segment damped Verlet ribbon nib & Navarasa chromatic ink
│   ├── akshara-classifier.js         # DANDA, VAKRA, MATRA & SHIROREKHA stroke recognizer & broken-loop guard
│   ├── devanagari-soundscape.js      # Mute-by-default <= 780 Hz D-E-G-A-B folk ensemble & spatial pitch glide
│   └── app.js                        # 60 Hz fixed-timestep loop, pointer/keyboard parity & reflection receipt
├── audio/
│   └── cues/                         # Content-hashed (FNV-1a) <= 780 Hz en_GB-alan-medium phonetic WAV clips
└── test/
    └── devanagari-odyssey.test.mjs   # Gates D1–D5 deterministic verification suite
```

### 6.3 Conclusion: Reclaiming Script Through Tactile Geometry

Whether Devanagari is lost to an LLM’s token-saving refactor or a Linux container’s missing font package (`U+0936`), the underlying lesson is the same: **infrastructure is never neutral**. When computational defaults quietly favor Latin text, preserving classical and living non-Latin scripts requires encoding their geometry directly into our tools.

By uniting the `Q16.16` Verlet ribbon physics of `Cosmic-Ballet-Traversal` with the zero-dependency stroke classification and `<= 780 Hz` sensory sanctuary of `Zen-Shodo-Koan-Brush-Sanctuary`, we turn script preservation into a restorative creative act. Rather than staring at static fonts—or broken tofu boxes—learners glide across a calm nocturnal sky, trace the curves and vertical spines of each *akṣara*, and draw the binding *śirorekhā* (शिरोरेखा) across the top, arriving at *Śānta* (शान्त) with both the script and their agency intact.

---

### References & Lineage

1. **Bharata Muni.** *Nāṭyaśāstra* (Chapters 6–7: *Rasādhyāya* & *Bhāvādhyāya*).
2. **Abhinavagupta.** *Abhinavabhāratī* (Exposition of *Śānta Rasa* as foundational ground *prakṛti* and thread *sūtra*).
3. **Hedling, B. S. (2026).** *Between Freehand Brush Geometry and Non-Visual Parity: Technical Primitives, Canvas Accessibility Limits, and Lessons from Multi-Sensory Game Design* (Version v1.0). Zenodo. `https://doi.org`
4. **Hedling, B. S. (2026).** *Epistemic Coevolution, Statutory Friction, and Sovereign Edge Governance*. Zenodo. `https://doi.org`
5. **Source Repositories:** `Borealiscodes/Cosmic-Ballet-Traversal` (`v1.0.0`), `Borealiscodes/Zen-Shodo-Koan-Brush-Sanctuary`, and `Borealiscodes/starlight-navarasa` (`v1.0`).

