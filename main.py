"""End-to-end demo: load DB into a trie, then run search_text on samples."""

from db_loader import insert_in_trie
from search import search_text


SAMPLE_TEXTS = [
    "patient reports headache and nausea after taking aspirin",
    "65 year old male with type 2 diabetes and atrial fibrillation on metformin and warfarin",
    "adverse event deep vein thrombosis post discharge started on lisinopril for hypertension",
    "severe stevens-johnson syndrome reaction to amoxicillin switched to alternative therapy",
    "mild rash no qt prolongation observed during the omeprazole trial",
]


def main():
    trie = insert_in_trie()
    print(f"Loaded trie with {len(trie.collect_words())} terms.\n")

    for text in SAMPLE_TEXTS:
        print(f"INPUT: {text}")
        results = search_text(trie, text)
        for phrase in sorted(results):
            print(f"  -> {phrase}")
        print()


if __name__ == "__main__":
    main()
