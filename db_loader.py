import sqlite3
from pathlib import Path

from trie import TrieNode

DB_PATH = Path(__file__).parent / "db" / "medical_terms.db"


def insert_in_trie():
    """Create a TrieNode (root) populated from every term in the SQLite DB."""
    trie = TrieNode()
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT term FROM terms").fetchall()
    conn.close()
    for (term,) in rows:
        trie.insert(term)
    return trie
