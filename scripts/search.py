"""
search.py
=========
OpenBété — Search and filter utilities for the Bété–French corpus.

Usage:
    from scripts.search import filter_by_category, search_french, search_bete

All functions accept the 'entries' list returned by load_corpus / get_entries.
"""

from typing import List, Dict, Any, Optional
import re


# ---------------------------------------------------------------------------
# Filter functions
# ---------------------------------------------------------------------------

def filter_by_category(entries: List[Dict], category: str) -> List[Dict]:
    """
    Return all entries matching the given semantic category.

    Parameters
    ----------
    entries : list of dict
    category : str
        E.g. 'greetings_and_social', 'food_and_eating', 'animals'

    Returns
    -------
    list of dict
    """
    return [e for e in entries if e.get("category") == category]


def filter_by_difficulty(entries: List[Dict], level: str) -> List[Dict]:
    """
    Filter by CEFR-style difficulty level: A1, A2, B1, B2.
    """
    return [e for e in entries if e.get("difficulty") == level]


def filter_by_intent(entries: List[Dict], intent: str) -> List[Dict]:
    """
    Filter by pragmatic intent: 'statement', 'question', 'command', 'greeting'.
    """
    return [e for e in entries if e.get("intent") == intent]


def filter_by_tense(entries: List[Dict], tense: str) -> List[Dict]:
    """
    Filter by grammatical tense: 'present', 'past', 'future', 'present_progressive'.
    """
    return [e for e in entries if e.get("tense") == tense]


# ---------------------------------------------------------------------------
# Search functions
# ---------------------------------------------------------------------------

def search_french(entries: List[Dict], query: str,
                  case_sensitive: bool = False) -> List[Dict]:
    """
    Search for a substring in French sentences.

    Parameters
    ----------
    entries : list of dict
    query : str
        Substring or regex pattern to search for.
    case_sensitive : bool, default False

    Returns
    -------
    list of dict
    """
    flags = 0 if case_sensitive else re.IGNORECASE
    return [e for e in entries if re.search(query, e.get("french", ""), flags)]


def search_bete(entries: List[Dict], query: str) -> List[Dict]:
    """
    Search for a substring in Bété sentences (case-sensitive, tonal).

    Parameters
    ----------
    entries : list of dict
    query : str
        Substring to search in Bété transcription.

    Returns
    -------
    list of dict
    """
    return [e for e in entries if query in e.get("bete_zedigbo", "")]


def get_by_id(entries: List[Dict], entry_id: str) -> Optional[Dict]:
    """
    Retrieve a single entry by its ID (e.g. 'OB-0001').
    Returns None if not found.
    """
    for e in entries:
        if e.get("id") == entry_id:
            return e
    return None


# ---------------------------------------------------------------------------
# Combined / advanced
# ---------------------------------------------------------------------------

def advanced_filter(entries: List[Dict],
                    category: Optional[str] = None,
                    difficulty: Optional[str] = None,
                    intent: Optional[str] = None,
                    tense: Optional[str] = None) -> List[Dict]:
    """
    Apply multiple optional filters simultaneously.

    Example
    -------
    >>> results = advanced_filter(
    ...     entries,
    ...     category="food_and_eating",
    ...     difficulty="A1",
    ...     intent="statement"
    ... )
    """
    result = entries
    if category:
        result = [e for e in result if e.get("category") == category]
    if difficulty:
        result = [e for e in result if e.get("difficulty") == difficulty]
    if intent:
        result = [e for e in result if e.get("intent") == intent]
    if tense:
        result = [e for e in result if e.get("tense") == tense]
    return result


def list_categories(entries: List[Dict]) -> List[str]:
    """Return a sorted list of all unique category values."""
    return sorted(set(e["category"] for e in entries if e.get("category")))


def list_intents(entries: List[Dict]) -> List[str]:
    """Return sorted list of all unique intent values."""
    return sorted(set(e["intent"] for e in entries if e.get("intent")))


# ---------------------------------------------------------------------------
# Quick demo
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    from pathlib import Path
    from load_corpus import load_corpus, get_entries

    root = Path(__file__).resolve().parent.parent
    corpus = load_corpus(root / "data" / "processed" / "corpus.json")
    entries = get_entries(corpus)

    print("=== Greetings ===")
    for e in filter_by_category(entries, "greetings_and_social"):
        print(f"  {e['french']} → {e['bete_zedigbo']}")

    print("\n=== Search: 'mange' ===")
    for e in search_french(entries, "mange")[:5]:
        print(f"  {e['french']} → {e['bete_zedigbo']}")

    print("\n=== A1 Sentences (first 5) ===")
    for e in filter_by_difficulty(entries, "A1")[:5]:
        print(f"  [{e['id']}] {e['french']} → {e['bete_zedigbo']}")
