"""
load_corpus.py
==============
OpenBété — Utility for loading the Bété–French parallel corpus.

Usage:
    from scripts.load_corpus import load_corpus, load_jsonl, load_csv
    corpus = load_corpus("data/processed/corpus.json")
"""

import json
import csv
from pathlib import Path
from typing import Union, List, Dict, Any


# ---------------------------------------------------------------------------
# Core loaders
# ---------------------------------------------------------------------------

def load_corpus(path: Union[str, Path]) -> Dict[str, Any]:
    """
    Load the full corpus from a JSON file.

    Parameters
    ----------
    path : str or Path
        Path to corpus.json

    Returns
    -------
    dict
        Dictionary with keys 'metadata' and 'corpus' (list of entries).

    Example
    -------
    >>> corpus = load_corpus("data/processed/corpus.json")
    >>> print(corpus["metadata"]["total_entries"])
    302
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Corpus file not found: {path}")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_jsonl(path: Union[str, Path]) -> List[Dict[str, Any]]:
    """
    Load corpus entries from a JSONL (JSON Lines) file.
    Preferred format for streaming large corpora.

    Parameters
    ----------
    path : str or Path
        Path to corpus.jsonl

    Returns
    -------
    list of dict
        Each dict is one sentence pair with all annotation fields.
    """
    path = Path(path)
    entries = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


def load_csv(path: Union[str, Path]) -> List[Dict[str, Any]]:
    """
    Load corpus entries from a CSV file.

    Parameters
    ----------
    path : str or Path
        Path to corpus.csv

    Returns
    -------
    list of dict
        Each dict is one sentence pair.
    """
    path = Path(path)
    entries = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            entries.append(dict(row))
    return entries


# ---------------------------------------------------------------------------
# Convenience accessor
# ---------------------------------------------------------------------------

def get_entries(corpus_or_path: Union[str, Path, Dict, List]) -> List[Dict[str, Any]]:
    """
    Accept a corpus dict, a list of entries, or a file path,
    and always return a list of entry dicts.

    This makes other functions path-agnostic.
    """
    if isinstance(corpus_or_path, list):
        return corpus_or_path
    if isinstance(corpus_or_path, dict):
        return corpus_or_path.get("corpus", [])
    # treat as file path
    path = Path(corpus_or_path)
    if path.suffix == ".json":
        return load_corpus(path)["corpus"]
    if path.suffix == ".jsonl":
        return load_jsonl(path)
    if path.suffix == ".csv":
        return load_csv(path)
    raise ValueError(f"Unsupported file extension: {path.suffix}")


# ---------------------------------------------------------------------------
# Quick demo
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import sys, os
    # Resolve path relative to repo root
    root = Path(__file__).resolve().parent.parent
    corpus_path = root / "data" / "processed" / "corpus.json"

    corpus = load_corpus(corpus_path)
    meta = corpus["metadata"]
    entries = corpus["corpus"]

    print("=" * 55)
    print("  OpenBété Corpus — Quick Load Demo")
    print("=" * 55)
    print(f"  Dataset  : {meta['name']}")
    print(f"  Dialect  : {meta['dialect']}")
    print(f"  Entries  : {meta['total_entries']}")
    print(f"  Pair     : {meta['language_pair'].upper()}")
    print("=" * 55)
    print("\nFirst 5 entries:\n")
    for entry in entries[:5]:
        print(f"  [{entry['id']}] FR : {entry['french']}")
        print(f"           BÉ : {entry['bete_zedigbo']}")
        print(f"           Cat: {entry['category']} | {entry['tense']} | {entry['difficulty']}")
        print()
