"""
export.py
=========
OpenBété — Export the corpus to multiple formats.

Supported output formats:
    - CSV
    - JSONL
    - TSV (tab-separated, for Moses/fairseq)
    - Parallel text files (src/tgt, for standard MT pipelines)
    - HuggingFace datasets format (as JSON)

Usage:
    python scripts/export.py --format tsv --output data/aligned/
"""

import argparse
import csv
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from load_corpus import load_corpus, get_entries


# ---------------------------------------------------------------------------
# Export functions
# ---------------------------------------------------------------------------

def export_csv(entries, out_path):
    """Export to CSV with all annotation fields."""
    fieldnames = ["id","french","bete_zedigbo","ipa","category",
                  "intent","tense","difficulty","english_translation","notes"]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(entries)
    print(f"  ✓ CSV  → {out_path} ({len(entries)} rows)")


def export_jsonl(entries, out_path):
    """Export to JSONL (one JSON object per line)."""
    with open(out_path, "w", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    print(f"  ✓ JSONL → {out_path} ({len(entries)} lines)")


def export_tsv(entries, out_path):
    """
    Export as two-column TSV (French \\t Bété).
    Compatible with Moses SMT and fairseq preprocessing.
    """
    with open(out_path, "w", encoding="utf-8") as f:
        for e in entries:
            f.write(f"{e['french']}\t{e['bete_zedigbo']}\n")
    print(f"  ✓ TSV  → {out_path} ({len(entries)} pairs)")


def export_parallel(entries, src_path, tgt_path):
    """
    Export as two separate plain text files (one sentence per line).
    Standard format for MT toolkits (fairseq, OpenNMT, Marian).
    """
    with open(src_path, "w", encoding="utf-8") as sf, \
         open(tgt_path, "w", encoding="utf-8") as tf:
        for e in entries:
            sf.write(e["french"] + "\n")
            tf.write(e["bete_zedigbo"] + "\n")
    print(f"  ✓ SRC  → {src_path}")
    print(f"  ✓ TGT  → {tgt_path}")


def export_huggingface(entries, out_path):
    """
    Export in HuggingFace datasets format.
    Can be loaded directly with datasets.load_dataset('json', ...).
    """
    hf_data = [
        {
            "translation": {
                "fr": e["french"],
                "bev": e["bete_zedigbo"]
            },
            **{k: v for k, v in e.items() if k not in ("french", "bete_zedigbo")}
        }
        for e in entries
    ]
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(hf_data, f, ensure_ascii=False, indent=2)
    print(f"  ✓ HF   → {out_path} ({len(entries)} entries)")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Export the OpenBété corpus to various formats."
    )
    parser.add_argument(
        "--format", choices=["csv","jsonl","tsv","parallel","huggingface","all"],
        default="all", help="Output format"
    )
    parser.add_argument(
        "--output", default="data/aligned/",
        help="Output directory"
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    out_dir = root / args.output
    out_dir.mkdir(parents=True, exist_ok=True)

    corpus = load_corpus(root / "data" / "processed" / "corpus.json")
    entries = get_entries(corpus)

    fmt = args.format
    print(f"\nExporting {len(entries)} entries to {out_dir}/\n")

    if fmt in ("csv", "all"):
        export_csv(entries, out_dir / "corpus.csv")
    if fmt in ("jsonl", "all"):
        export_jsonl(entries, out_dir / "corpus.jsonl")
    if fmt in ("tsv", "all"):
        export_tsv(entries, out_dir / "fr-bev.tsv")
    if fmt in ("parallel", "all"):
        export_parallel(entries, out_dir / "train.fr", out_dir / "train.bev")
    if fmt in ("huggingface", "all"):
        export_huggingface(entries, out_dir / "hf_dataset.json")

    print("\nDone.")
