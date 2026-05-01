"""Create a SQLite DB and seed it with a small clinical-terms vocabulary.

This is a toy dataset for the open-source demo; a production deployment
would load from a curated clinical dictionary an order of magnitude
larger, but the algorithm and schema are identical.
"""

from __future__ import annotations
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "medical_terms.db"

# (term, term_type, canonical or None)
SEED_TERMS: list[tuple[str, str, str | None]] = [
    # ---- Drugs (single-word) ----
    ("aspirin", "drug", None),
    ("ibuprofen", "drug", None),
    ("metformin", "drug", None),
    ("lisinopril", "drug", None),
    ("atorvastatin", "drug", None),
    ("paracetamol", "drug", "acetaminophen"),
    ("acetaminophen", "drug", None),
    ("prednisone", "drug", None),
    ("amoxicillin", "drug", None),
    ("omeprazole", "drug", None),
    ("warfarin", "drug", None),
    # ---- Drugs (multi-word) ----
    ("tylenol pm", "drug", None),
    ("advil liquid-gels", "drug", None),

    # ---- Adverse events (single-word) ----
    ("nausea", "adverse_event", None),
    ("vomiting", "adverse_event", None),
    ("dizziness", "adverse_event", None),
    ("headache", "adverse_event", None),
    ("rash", "adverse_event", None),
    ("fatigue", "adverse_event", None),
    # ---- Adverse events (2-word) ----
    ("myocardial infarction", "adverse_event", None),
    ("qt prolongation", "adverse_event", None),
    ("anaphylactic shock", "adverse_event", None),
    ("liver failure", "adverse_event", None),
    # ---- Adverse events (3-word) ----
    ("stevens-johnson syndrome", "adverse_event", None),
    ("deep vein thrombosis", "adverse_event", None),

    # ---- Indications (single-word) ----
    ("hypertension", "indication", None),
    ("diabetes", "indication", None),
    ("asthma", "indication", None),
    ("migraine", "indication", None),
    # ---- Indications (2-word) ----
    ("rheumatoid arthritis", "indication", None),
    ("atrial fibrillation", "indication", None),
    # ---- Indications (3-word) ----
    ("type 2 diabetes", "indication", None),
    ("chronic kidney disease", "indication", None),
]


def create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript("""
        DROP TABLE IF EXISTS terms;
        CREATE TABLE terms (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            term      TEXT NOT NULL,
            term_type TEXT NOT NULL,
            canonical TEXT
        );
        CREATE INDEX idx_term ON terms(term);
        CREATE INDEX idx_term_type ON terms(term_type);
    """)


def seed(conn: sqlite3.Connection) -> int:
    conn.executemany(
        "INSERT INTO terms (term, term_type, canonical) VALUES (?, ?, ?)",
        SEED_TERMS,
    )
    return len(SEED_TERMS)


def main() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        create_schema(conn)
        n = seed(conn)
        conn.commit()
        print(f"Seeded {n} terms into {DB_PATH}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
