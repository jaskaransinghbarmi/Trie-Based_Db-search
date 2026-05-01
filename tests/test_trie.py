from trie import TrieNode


def test_empty_trie():
    trie = TrieNode()
    assert trie.collect_words() == []
    assert trie.search("anything") is False
    assert trie.startswith("") is True  # every trie starts with the empty prefix


def test_insert_and_search_single_word():
    trie = TrieNode()
    trie.insert("aspirin")
    assert trie.search("aspirin") is True
    assert trie.search("ibuprofen") is False


def test_search_does_not_match_prefix():
    # Inserting "aspirin" must NOT make "asp" a valid full word -- only a prefix.
    trie = TrieNode()
    trie.insert("aspirin")
    assert trie.search("asp") is False
    assert trie.startswith("asp") is True


def test_insert_phrase_with_space():
    # Character-level trie treats spaces like any other character.
    trie = TrieNode()
    trie.insert("myocardial infarction")
    assert trie.search("myocardial infarction") is True
    # The intermediate path "myocardial" alone is NOT a stored term.
    assert trie.search("myocardial") is False
    # ...but it IS a valid prefix.
    assert trie.startswith("myocardial") is True


def test_startswith_misses_when_path_breaks():
    trie = TrieNode()
    trie.insert("aspirin")
    assert trie.startswith("aspirinx") is False
    assert trie.startswith("zzz") is False


def test_collect_words_returns_all_inserted():
    trie = TrieNode()
    for term in ["aspirin", "diabetes", "type 2 diabetes", "myocardial infarction"]:
        trie.insert(term)
    assert sorted(trie.collect_words()) == sorted([
        "aspirin",
        "diabetes",
        "type 2 diabetes",
        "myocardial infarction",
    ])


def test_collect_words_handles_shared_prefix():
    # "aspirin" and "asthma" share "a" -- both must come back distinct.
    trie = TrieNode()
    trie.insert("aspirin")
    trie.insert("asthma")
    words = trie.collect_words()
    assert sorted(words) == ["aspirin", "asthma"]


def test_shared_prefix_kept_distinct_for_search():
    trie = TrieNode()
    trie.insert("deep vein")
    trie.insert("deep vein thrombosis")
    assert trie.search("deep vein") is True
    assert trie.search("deep vein thrombosis") is True
    # Intermediate "deep" alone was never inserted as a complete word.
    assert trie.search("deep") is False


def test_collect_words_is_case_sensitive():
    # The bare TrieNode does no normalization -- case is preserved.
    trie = TrieNode()
    trie.insert("Aspirin")
    assert trie.collect_words() == ["Aspirin"]
    assert trie.search("aspirin") is False
    assert trie.search("Aspirin") is True
