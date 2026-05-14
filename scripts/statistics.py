"""
statistics.py
=============
OpenBété — Corpus statistics and frequency analysis.

Usage:
    python scripts/statistics.py

Outputs:
    - Summary statistics
    - Category distribution
    - Difficulty distribution
    - Token frequency (French and Bété)
    - Sentence length analysis
"""

from pathlib import Path
from collections import Counter
import json
import re
import sys

# Allow import from project root
sys.path.insert(0, str(Path(__file__).resolve().parent))
from load_corpus import load_corpus, get_entries


# ---------------------------------------------------------------------------
# Token utilities
# ---------------------------------------------------------------------------

def tokenize(text: str) -> list:
    """
    Simple whitespace + punctuation tokenizer.
    For Bété, this respects multi-character diacritics.
    """
    # Remove sentence-final punctuation, split on spaces
    text = re.sub(r"[?!.,;:\"'()\[\]{}]", "", text)
    return [t for t in text.split() if t]


def token_frequencies(entries: list, field: str) -> Counter:
    """Return token frequency counter for the given field ('french' or 'bete_zedigbo')."""
    tokens = []
    for e in entries:
        tokens.extend(tokenize(e.get(field, "")))
    return Counter(tokens)


def avg_length(entries: list, field: str) -> float:
    lengths = [len(tokenize(e.get(field, ""))) for e in entries]
    return sum(lengths) / len(lengths) if lengths else 0.0


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------

def print_separator(char="─", width=55):
    print(char * width)


def print_stats(entries: list):
    n = len(entries)

    print_separator("═")
    print("  OpenBété Corpus — Statistics Report")
    print_separator("═")
    print(f"\n  Total sentence pairs : {n}")
    print(f"  Avg French length    : {avg_length(entries, 'french'):.1f} tokens")
    print(f"  Avg Bété length      : {avg_length(entries, 'bete_zedigbo'):.1f} tokens")

    # Category distribution
    print("\n" + "─" * 55)
    print("  Semantic Categories")
    print("─" * 55)
    cats = Counter(e["category"] for e in entries)
    for cat, count in sorted(cats.items(), key=lambda x: -x[1]):
        bar = "█" * (count // 2)
        print(f"  {cat:<32} {count:>3}  {bar}")

    # Difficulty distribution
    print("\n" + "─" * 55)
    print("  Difficulty (CEFR-aligned)")
    print("─" * 55)
    diffs = Counter(e["difficulty"] for e in entries)
    for level in ["A1", "A2", "B1", "B2"]:
        count = diffs.get(level, 0)
        pct = count / n * 100
        bar = "█" * (count // 4)
        print(f"  {level}  {count:>3} ({pct:4.1f}%)  {bar}")

    # Intent distribution
    print("\n" + "─" * 55)
    print("  Pragmatic Intent")
    print("─" * 55)
    intents = Counter(e["intent"] for e in entries)
    for intent, count in sorted(intents.items(), key=lambda x: -x[1]):
        print(f"  {intent:<20} {count:>3}")

    # Tense distribution
    print("\n" + "─" * 55)
    print("  Grammatical Tense")
    print("─" * 55)
    tenses = Counter(e["tense"] for e in entries)
    for tense, count in sorted(tenses.items(), key=lambda x: -x[1]):
        print(f"  {tense:<30} {count:>3}")

    # Token frequencies
    print("\n" + "─" * 55)
    print("  Top 20 French Tokens")
    print("─" * 55)
    fr_freq = token_frequencies(entries, "french")
    for token, count in fr_freq.most_common(20):
        print(f"  {token:<20} {count:>4}")

    print("\n" + "─" * 55)
    print("  Top 20 Bété Tokens (Zédígbo)")
    print("─" * 55)
    be_freq = token_frequencies(entries, "bete_zedigbo")
    for token, count in be_freq.most_common(20):
        print(f"  {token:<20} {count:>4}")

    print_separator("═")
    print(f"  Unique French types  : {len(fr_freq)}")
    print(f"  Unique Bété types    : {len(be_freq)}")
    print(f"  Type/Token ratio FR  : {len(fr_freq)/sum(fr_freq.values()):.3f}")
    print(f"  Type/Token ratio BÉ  : {len(be_freq)/sum(be_freq.values()):.3f}")
    print_separator("═")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    corpus = load_corpus(root / "data" / "processed" / "corpus.json")
    entries = get_entries(corpus)
    print_stats(entries)
