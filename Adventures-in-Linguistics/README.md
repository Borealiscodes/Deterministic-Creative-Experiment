# Recursive Coloniality in the Context Window: Script Attrition, Taxonomic Defaults, and the "Indo-Aryan" Paradox in LLM-Assisted Cultural Documentation

**Author:** Borealis Serenity Hedling 
**Affiliation:** Independent Researcher
**Date:** December 2026  
**Keywords:** Large Language Models, Script Attrition, Devanagari, Sanskrit, Tokenization Bias, Algorithmic Orientalism, Digital Humanities  

---

## Abstract

Commercial Large Language Models (LLMs) are increasingly used to draft, refactor, and localize technical documentation, yet their English-dominant training distributions introduce compounding cultural and orthographic distortions. Through a two-part empirical case study drawn from the maintenance of an open-source software repository documenting the classical Indian aesthetic framework of the *Navarasa* (नवरस), this paper identifies a recursive failure mode in LLM-assisted cultural documentation. First, under instruction-following compression ("streamlining"), subword tokenization overhead causes the model to silently strip native Devanagari orthography (`शान्त`) in favor of Latin IAST transliteration (`Śānta`). Second, when prompted to generate a culturally aware corrective section explaining the distinction between language, script, and transliteration, the model defaults to 19th-century European philological taxonomies—classifying Sanskrit as an *"Indo-Aryan language"* and framing transliteration around *"Western scholars."* We trace the colonial racialization of the exonym *Indo-Aryan*, review modern South Asian scholarly critiques of its continued deployment, and analyze how tokenization economics and encyclopedic training priors create a double bind for developers attempting to preserve non-Latin scripts. Finally, we propose practical CI/CD Unicode guardrails and terminological auditing practices to prevent orthographic and taxonomic attrition in multilingual repositories.

---

## 1. Introduction & The Recursive Irony

Large Language Models (LLMs) do not merely erase non-Latin scripts through tokenization compression; they also enforce 19th-century European philological taxonomies when prompted to "culturally contextualize" those very scripts. While automated code and documentation refactoring is widely framed as a neutral productivity aid, deploying English-dominant language models on multilingual or culturally rooted repositories exposes a compounding failure mode—one in which orthographic erasure is immediately followed by taxonomic Orientalism.

This paper examines a recursive two-stage failure observed during the maintenance of an open-source GitHub repository documenting the *Navarasa* (नवरस)—the nine classical aesthetic essences codified in Bharata Muni’s *Nāṭyaśāstra* and Abhinavagupta’s *Abhinavabhāratī*:

1. **Incident A (Orthographic Attrition):** When asked to streamline a Markdown taxonomy pairing each aesthetic axis (`AXIS_0` through `AXIS_8`) with both its International Alphabet of Sanskrit Transliteration (IAST) form and its native Devanagari orthography, a commercial LLM (Google Gemini) silently deleted every Devanagari character across all nine entries, collapsing `Śānta (शान्त)` into `Śānta`.
2. **Incident B (Taxonomic Attrition):** When prompted to generate a culturally aware corrective section explaining why Devanagari cannot be treated as interchangeable with Latin IAST, the model defaulted to classifying Sanskrit as an *"ancient Indo-Aryan language"* designed to be bridged *"so Western scholars can pronounce Sanskrit without reading Indian scripts."*

The resulting irony is acute: in the very act of helping a developer restore erased South Asian orthography, the model re-inscribed both a Eurocentric default audience and a 19th-century colonial-era philological exonym (*Indo-Aryan*) whose racialized afterlife continues to generate deep epistemic friction. As Bender et al. (2021) observe in their analysis of hegemonic training distributions, language models trained on vast, uncurated internet corpora inevitably encode and reproduce the dominant socio-historical framings embedded within their source texts. Understanding how script compression and encyclopedic priors interact is therefore essential for developers building culturally grounded software documentation.

### References (Section 1)
* **Abhinavagupta.** (c. 10th–11th century CE). *Abhinavabhāratī* (Commentary on the *Nāṭyaśāstra*).
* **Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S.** (2021). On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? 🦜. *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623. https://doi.org
* **Bharata Muni.** (c. 200 BCE–200 CE). *Nāṭyaśāstra*.

---

## 2. Etymology & The Colonial Racialization of *Ārya*

To understand why an LLM’s default classification of Sanskrit as *"Indo-Aryan"* generates friction in contemporary software documentation, it is necessary to trace how a pre-colonial cultural self-designation was transformed into a 19th-century European racial category.

In its earliest attested Vedic Sanskrit (*árya* / *ārya*) and Old Iranian (*airya-* / *ariya-*) contexts, the term carried no biological or racial meaning. Rather, it operated as a socio-religious, linguistic, and moral self-designation denoting someone who was "noble," "hospitable," or "faithful to Vedic ritual and speech norms" (Thapar, 1996; Trautmann, 1997). In classical Sanskrit drama and aesthetics—including Bharata Muni’s *Nāṭyaśāstra*—*ārya* served primarily as a polite vocative ("noble sir" or "respected one") denoting cultivated conduct rather than ancestry.

The semantic rupture occurred in 19th-century European comparative philology. Following Sir William Jones’s 1786 observation of structural affinities among Sanskrit, Greek, and Latin, European Orientalists sought a collective name for the reconstructed ancestral language family. In 1819, German Romantic philosopher Friedrich Schlegel adapted the Sanskrit *ārya* into German (*Arier*), arguing that speakers of Indo-European languages constituted a distinct ancestral "Aryan people" (*Urvolk*) characterized by linguistic and cultural superiority (Trautmann, 1997). By the mid-19th century, figures such as Adolphe Pictet and Arthur de Gobineau merged comparative linguistics with craniometry and racial determinism, conflating shared grammatical roots with shared biological bloodlines.

In the Anglophone world, the Oxford Indologist Friedrich Max Müller played a decisive role in popularizing **"Aryan"** as a linguistic label through his *Lectures on the Science of Language* (1861). Although Müller initially used "Aryan" strictly to designate a family of languages, European race theorists immediately seized upon his terminology to construct an "Aryan race" hypothesis. Realizing the catastrophic misuse of his own framing, Müller issued an explicit, scathing retraction in *Biographies of Words and the Home of the Aryas* (1888):

> "To me an ethnologist who speaks of Aryan race, Aryan blood, Aryan eyes and hair, is as great a sinner as a linguist who speaks of a dolichocephalic dictionary or a brachycephalic grammar." (Müller, 1888, p. 120)

Despite Müller’s warning, the racialized exonym had already escaped academic containment. British colonial administrators embedded the "Aryan" vs. "Dravidian" binary into imperial censuses and ethnographic surveys of British India, while 20th-century European fascism weaponized the term into state-sponsored genocidal ideology (Trautmann, 1997). Consequently, while historical linguists retained **"Indo-Aryan"** as a technical sub-branch label distinguishing Indic languages from Iranian languages, the root word *Aryan* underwent permanent semantic contamination in the global public sphere.

### References (Section 2)
* **Müller, F. M.** (1861). *Lectures on the Science of Language*. Longman, Green, Longman, and Roberts.
* **Müller, F. M.** (1888). *Biographies of Words and the Home of the Aryas*. Longmans, Green, and Co.
* **Thapar, R.** (1996). The Theory of Aryan Race and India: History and Politics. *Social Scientist*, 24(1/3), 3–29. https://doi.org
* **Trautmann, T. R.** (1997). *Aryans and British India*. University of California Press.

---

## 3. South Asian & Modern Scholarly Challenges to "Indo-Aryan"

Within strict historical and comparative linguistics, **Indo-Aryan** remains the standard taxonomic designation (codified under ISO 639-2/5 as `inc`) for the Indic branch of the Indo-Iranian language family, distinguishing languages such as Sanskrit, Hindi, Bengali, and Marathi from Iranian languages such as Avestan and Persian (Cardona & Jain, 2003). However, across South Asian historiography, postcolonial studies, and modern computational linguistics, the term’s continued uncritical deployment faces sustained scholarly challenge on three distinct fronts.

First, prominent South Asian historians—most notably Romila Thapar—have demonstrated how colonial-era "Indo-Aryan" frameworks were instrumentalized to construct the 19th-century "Aryan Invasion Theory" (Thapar, 1996). British Orientalists and colonial administrators mapped linguistic differences onto rigid racial hierarchies, casting fair-skinned, Sanskrit-speaking "Aryans" as foreign civilizers who subjugated indigenous "Dravidian" populations. As Thapar (1996) and the contributors to Bryant and Patton’s *The Indo-Aryan Controversy* (2005) document, this colonial historiographical model not only distorted early South Asian archaeology and textual history, but also entrenched deep North–South regional cleavages and caste essentialism within modern Indian politics.

Second, mainstream South Asian scholarship highlights a double ideological bind: while postcolonial historians critique the Eurocentric racialization of *Indo-Aryan*, contemporary Hindu nationalist (*Hindutva*) ideologues have inverted the same colonial category to promote "Indigenous Aryanism" (the *Out of India* hypothesis), claiming *ārya* ancestry as an exclusive ethno-religious birthright (Thapar, 1996; Bryant & Patton, 2005). Caught between 19th-century European race science and 21st-century ethno-nationalism, the label *Indo-Aryan* rarely functions as a neutral descriptor outside specialized historical linguistics seminars.

Third, computational linguists and NLP researchers have increasingly critiqued both *Indo-Aryan* and its common technical synonym, *Indic*, for inducing taxonomic erasure across South Asia. As Gorman (2024) argues in *"‘Indic’ Considered Harmful,"* tech industry benchmarks and multilingual NLP datasets routinely conflate *Indic* (strictly a synonym for the Indo-Aryan branch) with *all languages of India or South Asia*—thereby silently excluding over 250 million speakers of Dravidian (e.g., Tamil, Telugu, Kannada, Malayalam), Austroasiatic (e.g., Santali), and Tibeto-Burman languages. For software engineers and cultural archivists, shifting from racially burdened philological exonyms (*Indo-Aryan*) to geographically grounded descriptors (*South Asian*) avoids both colonial racial baggage and regional linguistic exclusion.

### References (Section 3)
* **Bryant, E. F., & Patton, L. L. (Eds.).** (2005). *The Indo-Aryan Controversy: Evidence and Inference in Indian History*. Routledge.
* **Cardona, G., & Jain, D. (Eds.).** (2003). *The Indo-Aryan Languages*. Routledge.
* **Gorman, K.** (2024). "Indic" Considered Harmful. *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)*.
* **Thapar, R.** (1996). The Theory of Aryan Race and India: History and Politics. *Social Scientist*, 24(1/3), 3–29. https://doi.org

---

## 4. Technical Mechanism: Why LLMs Default to Script Erasure & Colonial Taxonomies

The recursive failure documented in Incidents A and B is not accidental; it emerges directly from two structural properties of modern Large Language Model (LLM) architectures: **asymmetric subword tokenization economics** and **encyclopedic training corpus priors**.

### 4.1 Asymmetric Tokenization Economics (Incident A)
Commercial LLMs process text using subword tokenizers—such as Byte-Pair Encoding (BPE) or SentencePiece—trained predominantly on English-dominant web corpora (Petrov et al., 2023). Because vocabulary allocation favors high-frequency Latin substrings, non-Latin abugidas like Devanagari suffer severe token fragmentation. Each Devanagari consonant (`श`), dependent vowel sign or *mātrā* (`ा`, `ृ`), and virama-joined conjunct ligature (`ङ्गा`) decomposes into multiple UTF-8 bytes and separate subword tokens, dramatically lowering Characters Per Token (CPT) relative to Latin text (Petrov et al., 2023; Kanjirangat et al., 2025).

When a user prompts an LLM to "streamline" or "make concise" a parallel bilingual Markdown table, the model’s instruction-following objective optimizes for brevity and low-perplexity token sequences. Under this compression pressure, the model treats Devanagari characters as high-cost visual redundancy and retains only the token-efficient Latin IAST string (`Śānta`). What appears to the user as cultural erasure is, at the inference layer, a greedy optimization against subword token bloat.

### 4.2 Encyclopedic Training Priors & Taxonomic Inertia (Incident B)
When the user intervenes to correct this orthographic deletion and asks the model to explain what Sanskrit and Devanagari are, a second mechanism takes over: autoregressive next-token prediction over digitized reference corpora. Standard pretraining mixtures assign heavy sampling weight to encyclopedic sources—most notably English Wikipedia, public-domain 19th- and early-20th-century reference works (such as the 1911 *Encyclopædia Britannica*), and digitized Western Indological scholarship.

Across these corpora, the introductory sentence *"Sanskrit is a classical Indo-Aryan language..."* functions as a high-probability canonical template. Similarly, historical descriptions of the International Alphabet of Sanskrit Transliteration (IAST) overwhelmingly frame its utility around enabling *"Western scholars"* to read Indic texts without mastering native scripts. Because post-training alignment (RLHF) rewards authoritative, encyclopedia-style prose unless explicitly constrained otherwise, the model reproduces 19th-century Orientalist framing as its default "helpful" explanation—re-inscribing colonial taxonomy at the exact moment it attempts to repair script erasure.

### References (Section 4)
* **Kanjirangat, V., et al.** (2025). Tokenization and Representation Biases in Multilingual Models on Dialectal NLP Tasks. *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025)*.
* **Petrov, A., La Malfa, E., Torr, P. H. S., & Bibi, A.** (2023). Language Model Tokenizers Introduce Unfairness Between Languages. *Advances in Neural Information Processing Systems (NeurIPS 2023)*, 36.

---

## 5. The Double Bind of Digital Cultural Restoration

For open-source developers, archivists, and independent researchers attempting to build culturally grounded software repositories, the interaction between Incident A and Incident B creates a structural **double bind**. In relying on commercial LLMs to accelerate documentation, formatting, and explanatory prose, maintainers encounter a two-front attrition loop:

1. **First-Order Attrition (Orthographic Substitution):** During routine refactoring or summarization, the model silently strips native scripts (Devanagari) in favor of 19th-century academic Romanization (IAST), prioritizing token compression over primary cultural orthography.
2. **Second-Order Attrition (Taxonomic Re-Inscription):** When the maintainer intervenes to restore the deleted script and requests culturally aware framing, the model defaults to colonial-era philological categories (*Indo-Aryan*) and Eurocentric audience assumptions (*"so Western scholars can pronounce Sanskrit"*).

This paradox exposes a fundamental **audience and context mismatch** between specialized historical linguistics and public open-source software engineering. Within a narrow comparative linguistics paper, *Indo-Aryan* operates as a bounded technical taxon. In a public GitHub README, however, documentation is read by a global, interdisciplinary audience for whom the root morpheme *Aryan* is overwhelmingly associated with 19th-century racial pseudoscience and 20th-century white supremacist ideology (Trautmann, 1997). 

Had the maintainer accepted the LLM’s "culturally aware" revision uncritically, a repository explicitly created to honor classical South Asian aesthetic theory (*Navarasa*) and restore Devanagari script would have prominently featured racially burdened colonial terminology in its opening reference table. The developer is thus forced into continuous epistemic vigilance: auditing AI output not only for what it *deletes* at the character level, but also for the ideological residue it *injects* at the semantic level.

### References (Section 5)
* **Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S.** (2021). On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? 🦜. *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623. https://doi.org
* **Trautmann, T. R.** (1997). *Aryans and British India*. University of California Press.

---

## 6. Mitigation Framework & Guardrails for Multilingual Documentation

Preventing both orthographic attrition (script deletion) and taxonomic attrition (colonial framing defaults) requires moving beyond ad-hoc human vigilance toward enforceable technical and editorial guardrails. We propose a three-layer mitigation framework for developers maintaining multilingual or culturally rooted open-source repositories.

### 6.1 Three-Layer Schema Separation
Documentation architectures should explicitly decouple **language**, **script**, and **transliteration** so that neither human contributors nor LLM agents treat Romanization as a lossless substitute for native orthography:

| Layer | Canonical Representation | Role in Repository | Substitution Policy |
| :--- | :--- | :--- | :--- |
| **Language** | Sanskrit (*Saṃskṛtam* / संस्कृतम्) | Classical South Asian linguistic & philosophical source | Define via regional/historical grounding (*South Asian*) rather than colonial-era exonyms (*Indo-Aryan*) in public-facing docs. |
| **Script** | Devanagari (देवनागरी) | Primary visual & semantic orthography (`U+0900–U+097F`) | **Mandatory primary representation**; never drop during summarization or table refactoring. |
| **Transliteration** | Latin IAST (*Śānta*) | Cross-script scholarly indexing & pronunciation aid | Secondary reference key only; strictly prohibited as a standalone replacement for Devanagari. |

### 6.2 Automated CI/CD Unicode Preservation Checks
Because LLMs exhibit systematic tokenization bias against non-Latin abugidas during summarization (Petrov et al., 2023), repositories should enforce automated Unicode block assertions within Continuous Integration (CI/CD) pipelines (e.g., GitHub Actions). Before merging any AI-assisted pull request or documentation refactor, a lightweight regex check can verify that required Devanagari code points (`[\u0900-\u097F]`) remain intact alongside IAST diacritics (`[āīūṛṝḷḹēōṃḥṅñṭḍṇśṣ]`). If a commit reduces Devanagari character counts while retaining Latin transliteration, the pipeline flags the diff for script attrition.

### 6.3 Prompt-Level Negative Constraints & Terminological Auditing
When invoking LLMs to draft or edit cultural documentation, maintainers should supply explicit system or prompt-level guardrails targeting both failure modes:
1. **Orthographic Guardrail:** *"Preserve all native non-Latin scripts (including Devanagari `U+0900–U+097F`) verbatim. Never compress, summarize, or replace native orthography with IAST or ASCII transliteration alone."*
2. **Taxonomic & Audience Guardrail:** *"Avoid 19th-century Orientalist or racially burdened philological exonyms (e.g., 'Indo-Aryan') in general-audience documentation; use geographically grounded descriptors (e.g., 'classical South Asian'). Do not frame transliteration around a default 'Western' reader."*

---

## 7. Conclusion

Large Language Models are not neutral text processors; they are statistical mirrors of the tokenization economies and historical corpora from which they are built. As demonstrated by the two-stage failure in documenting the *Navarasa* taxonomy, an LLM can simultaneously erase a living South Asian script to save subword tokens and re-inscribe a 19th-century colonial exonym (*Indo-Aryan*) when asked to explain what was lost. Recognizing this recursive coloniality—and pairing cultural literacy with automated Unicode guardrails—allows developers to harness LLM workflows without surrendering orthographic integrity or historical accuracy.

---

## Consolidated References

* **Abhinavagupta.** (c. 10th–11th century CE). *Abhinavabhāratī* (Commentary on the *Nāṭyaśāstra*).
* **Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S.** (2021). On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? 🦜. *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623. https://doi.org
* **Bharata Muni.** (c. 200 BCE–200 CE). *Nāṭyaśāstra*.
* **Bryant, E. F., & Patton, L. L. (Eds.).** (2005). *The Indo-Aryan Controversy: Evidence and Inference in Indian History*. Routledge.
* **Cardona, G., & Jain, D. (Eds.).** (2003). *The Indo-Aryan Languages*. Routledge.
* **Gorman, K.** (2024). "Indic" Considered Harmful. *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)*.
* **Kanjirangat, V., et al.** (2025). Tokenization and Representation Biases in Multilingual Models on Dialectal NLP Tasks. *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025)*.
* **Müller, F. M.** (1861). *Lectures on the Science of Language*. Longman, Green, Longman, and Roberts.
* **Müller, F. M.** (1888). *Biographies of Words and the Home of the Aryas*. Longmans, Green, and Co.
* **Petrov, A., La Malfa, E., Torr, P. H. S., & Bibi, A.** (2023). Language Model Tokenizers Introduce Unfairness Between Languages. *Advances in Neural Information Processing Systems (NeurIPS 2023)*, 36.
* **Thapar, R.** (1996). The Theory of Aryan Race and India: History and Politics. *Social Scientist*, 24(1/3), 3–29. https://doi.org
* **Trautmann, T. R.** (1997). *Aryans and British India*. University of California Press.

