from trie import TrieNode
from search import search_text


def make_trie():
    trie = TrieNode()
    for term in [
        "aspirin",
        "diabetes",
        "type 2 diabetes",
        "myocardial infarction",
        "stevens-johnson syndrome",
        "deep vein thrombosis",
    ]:
        trie.insert(term)
    return trie


def test_single_word_match():
    results = search_text(make_trie(), "patient took aspirin today")
    assert "aspirin" in results


def test_two_word_phrase_match():
    results = search_text(make_trie(), "acute myocardial infarction reported")
    assert "myocardial infarction" in results


def test_three_word_phrase_match():
    results = search_text(make_trie(), "patient has type 2 diabetes")
    assert "type 2 diabetes" in results
    # "diabetes" is also a known term -- both come back.
    assert "diabetes" in results


def test_hyphenated_token():
    results = search_text(make_trie(), "mild stevens-johnson syndrome")
    assert "stevens-johnson syndrome" in results


def test_multiple_matches():
    results = search_text(
        make_trie(),
        "patient with diabetes had myocardial infarction given aspirin",
    )
    assert {"diabetes", "myocardial infarction", "aspirin"}.issubset(results)


def test_no_match():
    results = search_text(make_trie(), "nothing relevant here at all")
    assert results == set()


def test_case_insensitive_via_search_text():
    # search_text() lowercases its input, so case shouldn't matter at this layer.
    results = search_text(make_trie(), "ASPIRIN and Aspirin and aspirin")
    assert results == {"aspirin"}


def test_returns_a_set():
    results = search_text(make_trie(), "aspirin aspirin aspirin")
    assert isinstance(results, set)
    assert results == {"aspirin"}
