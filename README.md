# OpenBété: A Low-Resource Bété–French Parallel Corpus

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Language: Bété](https://img.shields.io/badge/language-Bété%20(bev)-orange.svg)](https://glottolog.org/resource/languoid/id/bete1252)
[![Dialect: Zédígbo](https://img.shields.io/badge/dialect-Zédígbo%20%28Gagnoa%29-green.svg)]()
[![Corpus Size: 302 sentences](https://img.shields.io/badge/corpus-302%20sentences-blue.svg)]()
[![Status: Active](https://img.shields.io/badge/status-active-brightgreen.svg)]()

> *"A language dies when its last speaker dies. Digital preservation begins today."*

---

## Overview

**OpenBété** is an open-source, research-grade parallel corpus for the **Bété language** (ISO 639-3: `bev`), specifically the **Zédígbo dialect** spoken in the Gagnoa region of Côte d'Ivoire. The corpus provides **302 parallel sentence pairs** in French and Bété, annotated with semantic categories, pragmatic intent labels, grammatical tense, and difficulty levels.

This project addresses a critical gap in African NLP: Bété, spoken by an estimated 300,000–450,000 speakers, has **no existing publicly available machine-readable corpus**, no trained translation models, and minimal computational linguistic resources. OpenBété is a foundational step toward reversing this.

---

## Motivation

Approximately **2,000 of Africa's ~3,000 languages** are considered low-resource or endangered in the context of natural language processing. The consequences are profound:

- Speakers of these languages are **excluded from AI-driven tools** (translation, speech recognition, education)
- Cultural and oral knowledge encoded in these languages risks **permanent digital erasure**
- Computational linguistics research continues to concentrate on **less than 1% of the world's languages**

Bété is a **Kru language** of the Niger-Congo family, with complex tonal systems, agglutinative morphology, and oral literary traditions of significant cultural value. It deserves computational representation.

OpenBété is both a **research dataset** and a **cultural preservation initiative**.

---

## Academic Significance

| Dimension | Contribution |
|-----------|--------------|
| **NLP** | First public French–Bété parallel corpus; baseline for MT systems |
| **Linguistics** | Documented Zédígbo dialect with phonological notation |
| **Digital Humanities** | Machine-readable record of oral language |
| **African AI** | Contributes to the Masakhane / AfricaNLP ecosystem |
| **CEFR Annotation** | Difficulty-labeled sentences (A1–B2) for pedagogical use |

---

## Dataset Description

### Corpus Statistics

| Property | Value |
|----------|-------|
| Language pair | French → Bété (Zédígbo) |
| Total sentence pairs | 302 |
| ISO 639-3 code | `bev` |
| Glottolog | `bete1252` |
| Dialect | Zédígbo (Gagnoa, Côte d'Ivoire) |
| Script | Latin (with IPA diacritics) |
| Annotation scheme | Custom (see `docs/linguistic/annotation_guide.md`) |

### Semantic Categories

| Category | Count |
|----------|-------|
| `nature_and_environment` | 42 |
| `food_and_eating` | 33 |
| `education` | 22 |
| `general` | 74 |
| `home_and_village` | 19 |
| `actions_and_movement` | 18 |
| `animals` | 17 |
| `family` | 14 |
| `emotions_and_expressions` | 13 |
| `commerce` | 12 |
| `greetings_and_social` | 9 |
| `time_and_greetings` | 7 |
| `descriptions_and_states` | 7 |
| `health` | 6 |
| `social_roles` | 4 |
| `imperatives_and_commands` | 3 |
| `personal_states` | 2 |

---

## Sample Entries

```json
{
  "id": "OB-0001",
  "french": "Le chat dort",
  "bete_zedigbo": "sópù ŋɔù",
  "ipa": "",
  "category": "animals",
  "intent": "statement",
  "tense": "present",
  "difficulty": "A1",
  "english_translation": "The cat sleeps",
  "notes": ""
}
```

```json
{
  "id": "OB-0149",
  "french": "Je te salut",
  "bete_zedigbo": "é bálé èjì",
  "ipa": "",
  "category": "greetings_and_social",
  "intent": "greeting",
  "tense": "present",
  "difficulty": "A1",
  "english_translation": "I greet you",
  "notes": "Common informal greeting"
}
```

---

## Repository Structure

```
OpenBete/
├── data/
│   ├── raw/                        # Original source files (unmodified)
│   │   └── 300_sentences_zedigbo_original.txt
│   ├── processed/                  # Cleaned and annotated corpus
│   │   ├── corpus.json             # Full dataset (JSON)
│   │   ├── corpus.jsonl            # Streaming format (JSONL)
│   │   └── corpus.csv              # Spreadsheet-compatible (CSV)
│   └── aligned/                    # Future: sentence-aligned sub-corpora
│
├── metadata/
│   └── dataset_card.yaml           # HuggingFace-style dataset card
│
├── docs/
│   ├── linguistic/
│   │   ├── annotation_guide.md     # Annotation conventions
│   │   └── bete_phonology.md       # Phonological overview
│   └── api/
│       └── usage.md                # API and script documentation
│
├── scripts/
│   ├── load_corpus.py              # Corpus loading utilities
│   ├── statistics.py               # Corpus statistics
│   ├── search.py                   # Search and filter utilities
│   └── export.py                   # Export to various formats
│
├── notebooks/
│   └── 01_corpus_exploration.ipynb # Jupyter exploration notebook
│
├── app/
│   ├── app.py                      # Streamlit web interface
│   └── requirements.txt            # App dependencies
│
├── audio/
│   ├── recordings/                 # Future: native speaker recordings
│   └── tts/                        # Future: TTS outputs
│
├── configs/
│   └── dataset_config.json         # Dataset configuration
│
├── .github/
│   ├── ISSUE_TEMPLATE/             # Issue templates
│   └── workflows/                  # CI/CD (future)
│
├── README.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── LICENSE
└── .gitignore
```

---

## Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/OpenBete.git
cd OpenBete

# Install Python dependencies (for scripts and app)
pip install -r app/requirements.txt

# Quick test: load the corpus
python scripts/load_corpus.py
```

---

## Usage

### Load the corpus in Python

```python
from scripts.load_corpus import load_corpus

corpus = load_corpus("data/processed/corpus.json")
print(f"Loaded {len(corpus['corpus'])} sentence pairs")
```

### Filter by category

```python
from scripts.search import filter_by_category

greetings = filter_by_category(corpus, "greetings_and_social")
for entry in greetings:
    print(f"FR: {entry['french']}")
    print(f"BÉ: {entry['bete_zedigbo']}\n")
```

### Run corpus statistics

```bash
python scripts/statistics.py
```

### Launch the web app

```bash
cd app
streamlit run app.py
```

---

## Future Work

- [ ] **Phonetic transcription**: Complete IPA annotations for all 302 entries
- [ ] **English glosses**: Add English translations for cross-lingual access
- [ ] **Morphological annotation**: Morpheme segmentation and POS tagging
- [ ] **Audio recordings**: Native speaker audio for each sentence
- [ ] **Corpus expansion**: Target 5,000+ sentence pairs
- [ ] **Machine translation**: Fine-tune NLLB-200 or mBART on this corpus
- [ ] **Speech recognition**: Train wav2vec2 with audio data
- [ ] **Dialect comparison**: Compare Zédígbo with Guiberoua and Soubré dialects
- [ ] **HuggingFace Hub**: Publish dataset to `datasets` library
- [ ] **Pedagogical tools**: Bété language learning application

---

## Related Work and Context

This project aligns with and contributes to:

- **Masakhane** — community-driven NLP for African languages ([masakhane.io](https://www.masakhane.io))
- **AfricaNLP** — workshop series at ACL/EMNLP on African language NLP
- **NLLB (Meta AI)** — No Language Left Behind translation initiative
- **Endangered Languages Project** — digital preservation of at-risk languages

---

## Contributing

We welcome contributions from:
- Native Bété speakers (translations, corrections, audio)
- Computational linguists (annotation, modeling)
- NLP researchers (tooling, baselines)
- Cultural preservation advocates

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## Citation

If you use OpenBété in your research, please cite:

```bibtex
@misc{openbete2025,
  title     = {{OpenBété: A Low-Resource Bété–French Parallel Corpus for NLP and Digital Preservation}},
  author    = {OpenBété Contributors},
  year      = {2025},
  url       = {https://github.com/YOUR_USERNAME/OpenBete},
  note      = {Zédígbo dialect, Gagnoa, Côte d'Ivoire. Version 1.0.0}
}
```

---

## License

- **Corpus data**: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- **Code**: [MIT License](LICENSE)

You are free to use, share, and adapt this dataset with appropriate attribution.

---

## Acknowledgements

This corpus was compiled with contributions from native Zédígbo Bété speakers in Gagnoa, Côte d'Ivoire. We are deeply grateful to the community for sharing their language and trusting us with its digital preservation.

---

*OpenBété is part of a broader effort to ensure that African languages are represented in the age of artificial intelligence.*
