# Contributing to OpenBété

Thank you for your interest in contributing to OpenBété. This project depends on the knowledge of native Bété speakers, computational linguists, and NLP researchers alike.

## Ways to Contribute

### 1. Native Speakers
- **Verify translations**: Check French–Bété pairs for accuracy, naturalness, and dialect consistency
- **Add missing data**: Provide IPA transcriptions, English glosses, or notes
- **Record audio**: Provide pronunciation recordings for the audio corpus
- **Extend the corpus**: Contribute new sentence pairs in thematic areas we're missing

### 2. Linguists
- **Morphological annotation**: Add morpheme boundaries and POS tags
- **Improve the annotation guide**: Correct or extend linguistic conventions
- **Dialectal notes**: Document differences from other Bété dialects

### 3. NLP Researchers / Engineers
- **Python scripts**: Improve or add utilities in `scripts/`
- **Baselines**: Train and evaluate MT or classification models; report results
- **HuggingFace integration**: Help publish the dataset to the HuggingFace Hub
- **Bug fixes**: Fix issues in the code or data

## Contribution Process

1. **Fork** the repository
2. **Create a branch**: `git checkout -b feature/my-contribution`
3. **Make changes** with clear, documented commits
4. **Test** any code changes
5. **Submit a Pull Request** with a clear description

## Data Contribution Guidelines

When submitting new or corrected sentence pairs:
- Use UTF-8 encoding
- Follow the existing field schema (see `metadata/dataset_card.yaml`)
- Use standard IPA notation for phonetic transcription
- Include a `notes` field explaining any unusual features

## Code of Conduct

All contributors are expected to follow our [Code of Conduct](CODE_OF_CONDUCT.md). This project is built in a spirit of cultural respect and linguistic solidarity.

## Questions?

Open an issue or start a discussion on GitHub. We especially welcome input from the Bété-speaking community in Gagnoa and throughout Côte d'Ivoire.
