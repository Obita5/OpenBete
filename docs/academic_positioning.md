# Academic Positioning — OpenBété

## Research Abstract

**OpenBété: A Low-Resource Bété–French Parallel Corpus for NLP and Digital Preservation**

We present OpenBété, the first publicly available parallel corpus for the Bété language (ISO 639-3: `bev`), specifically the Zédígbo dialect of the Gagnoa region, Côte d'Ivoire. Bété is a Kru language of the Niger-Congo family spoken by an estimated 300,000–450,000 people. Despite its speaker community size, it remains entirely absent from existing multilingual NLP datasets, translation benchmarks, and pretrained language models.

The corpus consists of 302 parallel sentence pairs in French and Bété, manually compiled from community sources and annotated with semantic categories (17 domains), pragmatic intent labels, tense markers, and CEFR-aligned difficulty levels. We describe the annotation methodology, corpus statistics, and distribution characteristics. We release the dataset under CC BY 4.0 alongside Python utilities, a web-based corpus explorer, and documented conventions for future annotation extension.

OpenBété is positioned as a seed corpus for downstream NLP tasks including machine translation, intent classification, and eventual speech recognition. It contributes to the growing ecosystem of African language NLP resources (Masakhane, AfricaNLP, NLLB) and establishes a replicable pipeline for similarly endangered Kru languages.

---

## DAAD Project Presentation

**Project Title:** OpenBété: A Low-Resource Bété–French Parallel Corpus for NLP and Digital Preservation

**Applicant Field:** Computational Linguistics / African Language NLP / Digital Humanities

**Target Institution:** [To be specified — e.g. University with strong NLP or African studies program]

---

### Project Description

This project develops the first computational linguistic resource for the Bété language (Zédígbo dialect), a seriously under-resourced African language from Côte d'Ivoire. The core deliverable is a parallel corpus of 300+ French–Bété sentence pairs, annotated according to established NLP conventions and released openly on GitHub and HuggingFace Hub.

The work sits at the intersection of three research communities:

1. **Low-resource NLP**: The project directly addresses the data scarcity problem for languages outside the Global North's linguistic mainstream. Techniques for extending, augmenting, and leveraging small corpora (data augmentation, transfer learning from related languages, cross-lingual representations) will be central to any downstream modeling work.

2. **African computational linguistics**: The Masakhane initiative has demonstrated that community-driven corpus construction, combined with modern pretrained models like mBERT and NLLB-200, can yield meaningful NLP tools for African languages even with limited data. OpenBété applies this model to the Kru family, which remains essentially unrepresented in existing multilingual benchmarks.

3. **Digital language preservation**: Language documentation has historically been the domain of field linguists producing grammars and dictionaries. This project demonstrates how computational methods—corpus design, annotation pipelines, version control, open licensing—can extend that tradition into a form compatible with AI-era research infrastructure.

---

### Research Objectives

1. **Immediate**: Publish a clean, documented, and versioned parallel corpus with full metadata and annotation conventions.
2. **Short-term** (during DAAD fellowship): Expand to 1,000+ sentence pairs; complete IPA transcriptions; add English glosses.
3. **Medium-term**: Fine-tune a multilingual translation model (NLLB-200 or mBART-50) on the corpus; evaluate using BLEU and chrF metrics; publish findings.
4. **Long-term**: Develop a speech corpus with native speaker recordings; explore ASR (automatic speech recognition) using wav2vec2; build a public Bété language learning tool.

---

### Relevance to the DAAD Program

This project exemplifies the DAAD's commitment to international academic exchange in service of global challenges. Language extinction is an irreversible cultural loss. Computational preservation—making a language machine-readable, searchable, and usable in AI systems—is a modern extension of the humanistic mission of universities.

By conducting this work at a German institution with strong NLP infrastructure and access to international collaborative networks (ACL, EMNLP, AfricaNLP), this project will gain scientific rigor, international visibility, and methodological depth that cannot be achieved independently. The results will benefit both the scientific community and the Bété-speaking community in Côte d'Ivoire.

---

## Future Research Directions

### 1. Corpus Expansion
The current 302 sentences are a seed. Expanding to 5,000–10,000 pairs would enable statistical machine translation baselines and allow fine-tuning of pretrained multilingual models.

### 2. Machine Translation
Using the corpus as training data for fine-tuning **NLLB-200** (Meta AI's No Language Left Behind model, which covers 200 languages but not Bété). Even with limited data, few-shot and transfer learning approaches may yield useful baselines.

### 3. Morphological Analysis
Bété is morphologically complex with tonal distinctions, verb-final particles, and complex noun phrases. Annotating morpheme boundaries would enable training of morphological analyzers and improve tokenization for downstream NLP.

### 4. Speech Corpus and ASR
Partnering with native speakers to record the 302 sentences would create an audio corpus enabling:
- Acoustic phonetic analysis
- Tone modeling
- wav2vec2-based automatic speech recognition training

### 5. Text-to-Speech (TTS)
A sufficient audio corpus would enable training a neural TTS system (e.g. Coqui TTS), producing synthetic Bété speech and enabling accessibility tools for speakers with low literacy.

### 6. Cross-lingual Transfer
Bété belongs to the Kru family alongside Dida, Wè, and other languages. Cross-lingual transfer experiments—training on one Kru language and testing on another—could reveal genetic proximity and improve all Kru NLP resources simultaneously.

### 7. LLM Integration
With a sufficient dataset, it becomes possible to:
- Add Bété to the pretraining mixture of a multilingual LLM
- Instruction-tune an existing model for French ↔ Bété translation
- Evaluate cultural and linguistic knowledge of Bété in existing LLMs

### 8. Educational Technology
The annotated corpus, especially its CEFR difficulty labels and semantic categories, is directly usable for:
- Building a Bété language learning app
- Generating vocabulary exercises
- Creating digital reading materials for literacy programs

---

*This document is part of the OpenBété v1.0.0 release. For the latest version, see the GitHub repository.*
