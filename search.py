from db_loader import insert_in_trie


def search_text(trie, text):
    lower_text = text.lower()
    individual_words = lower_text.split()
    ans = set()

    for i in individual_words:
        temp = trie.search(i)
        if temp:
            ans.add(i)

    for i in range(len(individual_words)):
        for window in range(1, 4):  # 1-word, 2-word, and 3-word phrases
            phrase = " ".join(individual_words[i:i + window])
            if trie.search(phrase):
                ans.add(phrase)

    return ans


if __name__ == "__main__":
    trie = insert_in_trie()
    print(trie.collect_words())
    results = search_text(trie, "The patient was prescribed aspirin for headache and reported nausea")
    print(results)
