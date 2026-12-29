# Progress log

A day-by-day record of how whisper_normalizer is built and maintained,
reconstructed from the git history. Dates are commit dates; missing days are
days without commits.

<!-- effort:start -->
## Effort to maintain

Computed from git history, 21 Mar 2023 to 27 Dec 2026. Regenerate with `.agents/skills/progress-log/scripts/effort.py`; do not edit by hand.

| Period | Active days | Commits | By maintainer | By others | Maintainer hours (est.) | Issues opened | PRs opened |
|---|---|---|---|---|---|---|---|
| 2023 | 2 | 17 | 17 | 0 | 4 | 3 | 4 |
| 2024 | 14 | 55 | 47 | 8 | 11 | 9 | 4 |
| 2025 | 16 | 48 | 45 | 3 | 16 | 1 | 3 |
| 2026 (to 27 Dec) | 20 | 107 | 84 | 23 | 15 | 4 | 7 |
| **All time** | 52 | 227 | 193 | 34 | 46 | 17 | 18 |

**Last 12 months:** 20 active days, 107 commits, about 15 maintainer hours (1.3 a month). Work was bursty, on 6 of the months; busiest by active days: Dec 2026 (6), Jul 2026 (4), Aug 2026 (3).

| Kind of work | Commits, all time | Commits, last 12 months |
|---|---|---|
| Code, notebooks and tests | 128 | 69 |
| Releases | 52 | 24 |
| Docs and repo upkeep | 28 | 7 |
| CI and packaging | 19 | 7 |

Commits by author type: maintainer 193, AI agent 18, contributors 14, bots 2.

**Reading the hours:** git records when work was committed, not how long it took. The estimate adds the gaps of up to 2 h between one author's commits, plus 30 min per session. It leaves out issue triage, PR review, research and AI-agent run time, so treat it as a floor. AI assistance also makes recent commit counts a poor guide to human time.
<!-- effort:end -->

## Day-by-day log

### Day 1 — Tue, 21 Mar 2023

- **Started the project.** Initial commit and nbdev scaffolding with `nbs/` (`ed3e61c`, `5d8a724`, `69b0420`, `c47942d`).
- **Ported Whisper's normalizers.** First version of `BasicTextNormalizer` and `EnglishTextNormalizer`, released as 0.0.1 (`f65fe64`).

### Day 2 — Wed, 22 Mar 2023

- **Wrote the docs and released 0.0.2.** Index page, module docs, README and the first `CHANGELOG.md`; closed #1 and #2 (`e35d714`, `650cb35`, `085bcf3`).

### Day 3 — Sun, 4 Feb 2024

- **Followed Whisper's 2024 Q1 changes** in 0.0.3 (`2cdfe2b`, `0695292`).
- **Added Malayalam normalization** in 0.0.4 (`0ded881`, `2d46103`).

### Day 4 — Tue, 6 Feb 2024

- **Added Indic normalizers** derived from `indic-nlp-library`, fixed `BasicTextNormalizer` for non-English scripts and credited the upstream projects; 0.0.6 (`05ccc14`, `577a984`, `3687499`).

### Day 5 — Thu, 8 Feb 2024

- **Moved Malayalam normalization to the Whisper interface** (#8) and released 0.0.7 (`4807509`, `58363ac`).

### Day 6 — Fri, 9 Feb 2024

- **Added Malayalam unit tests and Samvruthokaram normalization**, by Kavya Manohar (`827ea3f`, `793e796`, `ebdfedb`), with README instructions for running them (`a47c00b`).

### Day 7 — Sat, 10 Feb 2024

- **Merged the Malayalam improvements** (PR #11).
- **Made the Indic normalizers follow the Whisper interface** and fixed #10; 0.0.8 (`af3e44e`, `e466f27`, `d9f25d4`).

### Day 8 — Wed, 14 Feb 2024

- **Added GitHub issue templates** (`ec84817`).

### Day 9 — Sat, 9 Mar 2024

- **Added `FUNDING.yml`** (`95dfe74`, `6641254`).

### Day 10 — Tue, 12 Mar 2024

- **Added README badges and formatted the code** (`ff866f9`, `8b78d83`).

### Day 11 — Tue, 19 Mar 2024

- **Updated the funding links** (`1d18214`, `7751f5a`).

### Day 12 — Mon, 15 Apr 2024

- **Updated the funding links again** (`812c6af`).

### Day 13 — Wed, 5 Jun 2024

- **Added `HindiNormalizer`** and removed `UrduNormalizer` and `IndicNormalizerFactory`; 0.0.9 (`cb854a6`, `453ee2e`).

### Day 14 — Mon, 10 Jun 2024

- **Released 0.0.10** with README updates (`6c4f5f5`, `457d8da`).

### Day 15 — Fri, 5 Jul 2024

- **Fixed `HindiNormalizer` inheritance** from `DevanagariNormalizer`, by Nishant Bhansali (#18, `09861ac`).

### Day 16 — Tue, 26 Nov 2024

- **Fixed a broken citation link**, by LucunJi (#20, `21d1b08`).

### Day 17 — Sun, 2 Mar 2025

- **Released 0.1.0.** Indic number normalization through `indic-num2words`, and no more network call in `EnglishTextNormalizer` (`6533d89`, `e363736`).

### Day 18 — Wed, 16 Apr 2025

- **Added common informal English contractions**, by Mario Shafiei (#22, `14a12f3`).

### Day 19 — Sat, 19 Apr 2025

- **Moved build metadata to `pyproject.toml`** and released 0.1.1 (`af8aabb`, `9864e5a`).
- **Moved the Malayalam tests into the notebooks** and updated CI (`7f893ee`, `3371047`).

### Day 20 — Sat, 26 Apr 2025

- **Expanded the English spelling data** with @qiisziilbash's changes; 0.1.2 (`364b0c7`).

### Day 21 — Sun, 4 May 2025

- **Switched to AI4Bharat's number-to-words package** (`55662ff`).
- **Added `PunjabiNormalizer`**; 0.1.3 (`5ffb12e`).

### Day 22 — Mon, 5 May 2025

- **Added `tts_mode` to the Indic normalizers** for currencies, decimals, URLs, e-mail addresses and symbols; 0.1.4 (`394bd4f`, `73f1971`).

### Day 23 — Tue, 6 May 2025

- **Shipped four releases, 0.1.5 to 0.1.8.** Removed the obsolete `indic_normalizer` module, modernised packaging, added `HindiNormalizer` with TTS support and improved spoken URLs (`25610cf`, `f5a5dfb`, `e44b620`, `7100b52`).

### Day 24 — Wed, 7 May 2025

- **Added acronym expansion and fixed website handling** in Indic TTS mode; 0.1.9 (`04d2d73`).

### Day 25 — Thu, 8 May 2025

- **Fixed regressions and CI** in 0.1.10 and 0.1.11 (`7f26747`, `f9218bb`, `23cf561`).

### Day 26 — Sat, 7 Jun 2025

- **Fixed spelling-data loading on Python 3.9**, by BakerBunker (#23, `c296e65`); 0.1.12 (`39d45c7`).

### Day 27 — Mon, 16 Jun 2025

- **Added a REST API and Docker setup to the sample web app**, by chakka-guna-sekhar-venkata-chennaiah (#24, `038ec6b`).
- **Added a hello-world example notebook** (`2294952`).

### Day 28 — Fri, 15 Aug 2025

- **Formatted the code and updated the README** (`eb08f24`, `52b7096`).

### Day 29 — Sat, 20 Sep 2025

- **Updated the README** (`db8ec7c`).

### Day 30 — Mon, 22 Sep 2025

- **Added `SECURITY.md`** (`26a34a1`, `7288203`).

### Day 31 — Thu, 2 Oct 2025

- **Pinned the sample web app's requirements** (`1fef180`).

### Day 32 — Mon, 6 Oct 2025

- **Added `humans.txt`, removed `CHANGELOG.bak` and updated the README** (`d2ffe3d`, `ef42591`, `756f0a5`).

### Day 33 — Thu, 16 Jul 2026

- **Migrated to nbdev v3** and added `AGENTS.md` (`9b1f22a`, `a2d4014`).
- **Added `preserve_marks=True` to `BasicTextNormalizer`**, after #25 from Gazzara-lab; 0.1.13 (`1364e90`, `0bcb607`).

### Day 34 — Fri, 17 Jul 2026

- **Added languages and OI-WER evaluation utilities** (`98e0b71`, `65ecca3`).
- **Switched to the published `indic-numtowords` package** (`02a3273`).
- **Rebuilt the changelog from the full history**, released 0.1.14 and fixed CI (`257856d`, `4a02c0c`, `8423269`).

### Day 35 — Sat, 25 Jul 2026

- **Added FLEURS and latency benchmarks** (`7c56555`, not on main).

### Day 36 — Sun, 26 Jul 2026

- **Added French, Spanish, Arabic, Chinese and Russian normalizers**; 0.1.15 (`c62f42e`, `a20de36`).
- **Removed the obsolete `core` module** (`70b5efa`).
- **Wrote the release-note guidance and the 1.0 release plan** (`15cfc3f`, `91c6b65`).

### Day 37 — Sat, 1 Aug 2026

- **Reworked the multilingual normalizer and language support** (`db1362a`, `42cee8f`).
- **Fixed `tts_mode` setup in `BengaliNormalizer`** (`1b76003`).

### Day 38 — Mon, 10 Aug 2026

- **Updated the test and release workflows, security policy and README** (`a51dbb1`, `5ec9bc9`, `5059501`, `d429312`).

### Day 39 — Tue, 11 Aug 2026

- **Extended the international, multilingual and evaluation modules** and their notebooks (`cc371a5`, `211caac`).
- **Revised the 1.0 release plan** and widened the CI Python matrix (`9183422`, `6174664`).

### Day 40 — Wed, 16 Sep 2026

- **Added a progress log and architecture notes** (`addbf27`, `cea37fb`, PR #26).
- **Updated the CI workflows** (`1db772b`).

### Day 41 — Sat, 26 Sep 2026

- **Added a Python usage example and fixed the hello-world notebook** (`2184863`).

### Day 42 — Fri, 9 Oct 2026

Committed by Claude, the AI agent.

- **Added the `Normalizer` entry point** with a registry-driven capability table, replacing `get_normalizer` (`0cb8649`, `7628dc7`, `4773659`).
- **Added English `tts_mode`**, including ordinals and sub-dollar prices (`4b1bb69`, `1e27d00`).
- **Unified the Indic TTS pipeline** and fixed symbol, spacing and native-digit bugs (`79a2095`, `e055d11`).
- **Required Python 3.11**, built the sdist in CI and prepared 1.0.0a1 (`88e540d`, `0ecc651`).
- **Cleaned up docs.** Added agent skill config, updated the security policy, and removed the release plan, progress log and architecture notes (`e149bff`, `6814a7e`, `878bdfa`, `d94eacf`).

### Day 43 — Fri, 16 Oct 2026

- **Renumbered the notebooks** and fixed documentation page names (`a399a0a`).

### Day 44 — Sat, 31 Oct 2026

- **Released 1.0.0.**
- **Fixed English and French number handling and TTS currencies** (`72a83d0`, `430394c`).
- **Fixed Indic `tts_mode` edge cases and made `BasicTextNormalizer` picklable** (`78fda42`, `e3bc0f3`).
- **Removed the GitHub release workflow** (`3b432f6`).

### Day 45 — Tue, 10 Nov 2026

- **Fixed English possessives and indefinite-pronoun contractions**; 1.0.1 (`57b4118`, `c8c727c`, `7fb49b0`).
- **Added `uv.lock` and simplified the README** (`2256375`, `e0b3718`).

### Day 46 — Sat, 14 Nov 2026

- **Dependabot proposed a `tornado` bump** to 6.6.1 (`5d8754a`).

### Day 47 — Sat, 5 Dec 2026

- **Merged the `tornado` bump** (PR #28).
- **Cut the memory used by WER and alignment**, by Claude (`f7277aa`, PR #31, closed; not on main).

### Day 48 — Thu, 17 Dec 2026

- **kdmelon contributed opt-in English number and address rules** (`ea814c9`, PR #30, for #29).

### Day 49 — Sat, 19 Dec 2026

- **Saumya Aghera fixed spoken currency with scale words**, so `$5 million` reads "five million dollars" in `tts_mode` (`023358d`, `1bfd38d`, PR #32, for #33).

### Day 50 — Sun, 20 Dec 2026

- **Released 1.1.0** (PR #34).
- **Applied the new English rules by default** and fixed street, unit, sign and clock-time cases (`89f1794`, `2e45804`, `dbf6c84`, `de441a9`).
- **Added `compat="whisper"`**, tested against a pinned copy of OpenAI's normalizers (`c9a2cfb`, `7a7f09e`).
- **Removed the `evaluation` module** to keep the package to normalization (`6d89f3b`, `cafa420`).
- **Documented the differences from Whisper** and reorganised the docs (`090da79`, `c5775d7`, `db7fa71`).

### Day 51 — Tue, 22 Dec 2026

- **Dependabot proposed a `docutils` bump** to 0.23.1 (`ebfd627`).

### Day 52 — Sun, 27 Dec 2026

- **Merged the `docutils` bump** (PR #35, `bcc5345`).
