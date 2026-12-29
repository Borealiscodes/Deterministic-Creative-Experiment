# Case Study in Digital Impermanence (*Anityatā*): The `holybooks.com` Domain Hijack

> **Repository Artifact:** `LINK_ROT_CASE_STUDY.md`  
> **Context:** Discovered during the accessibility and link-hygiene audit of `awesome-sanskrit-fork` (`v1.0`, December 2026).  
> **Lesson Learned:** Nothing on the open web is permanent—not even a domain dedicated to timeless scripture.

---

## What Happened?

When auditing an unmaintained Sanskrit resource list (~3 years stale), we inspected eight legacy links pointing to `holybooks.com` that originally hosted free, public-domain PDF translations of foundational Indian texts.

Instead of scriptures, every single URL now resolves to an affiliate page titled **"Online Casino Malaysia"** (updated November 2026), ranking 22 offshore gambling sites alongside promotional deposit-match offers. This is a textbook **expired-domain takeover**: an SEO affiliate operation acquired the lapsed domain to capture inbound backlinks from old GitHub repositories and academic directories.

---

## Side-by-Side Comparison: Expected Scripture vs. Live Page

### 1. The *Bhagavad Gītā* vs. Top-Ranked Casino Bonus
* **What the upstream list promised:** Shri Purohit Swami's English translation of the *Bhagavad Gītā* (all 18 chapters on selfless action and detachment).
* **What the live URL actually served:** A #1 "Top Pick" banner for **BK8** offering a 288% welcome bonus up to MYR 2,880, complete with a "Play Now" button.

### 2. The *Yoga Sūtras of Patañjali* vs. Wagering Multipliers
* **What the upstream list promised:** Classical aphorisms on mental stillness (*citta-vṛtti-nirodhaḥ*) and meditative discipline.
* **What the live URL actually served:** Worked arithmetic explaining 35x bonus wagering requirements, slot spin counts, and withdrawal caps.

### 3. The *Ṛgveda* & *Upaniṣads* vs. Offshore Licensing Disclaimers
* **What the upstream list promised:** Ancient Vedic hymns and Vedāntic dialogues on *Brahman* and *Ātman*.
* **What the live URL actually served:** A 22-operator ranking table (including Gembet, We88, and 1xBet) paired with regional legal notices and "18+ T&Cs apply" footers.

### 4. The *Arthaśāstra* vs. MYR Payment Rails
* **What the upstream list promised:** Kauṭilya's ancient treatise on governance, economics, and statecraft.
* **What the live URL actually served:** Comparisons of deposit speeds for local bank transfers, e-wallets, prepaid vouchers, and cryptocurrency cash-outs.

---

## Why This Matters for Curated Repositories

1. **Stale "Awesome" Lists Are Attack Vectors:** Unmaintained directories pass their reputation directly to whoever buys an expired domain later.
2. **Screen Readers Hit Walls First:** Blind and low-vision learners relying on assistive tech can waste minutes navigating hijacked casino tables before realizing a scripture link was compromised.
3. **Automated CI Prevents Regressions:** Adding a `BLOCKED_DOMAINS` check to `tools/audit_links.py` ensures compromised domains can never sneak back in through future pull requests.

---

## How We Mitigated It

* **Purged all 8 compromised links** from `README.md`.
* **Replaced them with verified public-domain archives** (`sacred-texts.com`, `archive.org`, and `onlinebooks.library.upenn.edu`).
* **Documented the incident** as a real-world example of *anityatā* (impermanence) in digital preservation.
