class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

    def insert(self, word):
        current = self
        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.is_end = True

    def search(self, word):
        current = self
        for char in word:
            if char in current.children:
                current = current.children[char]
            else:
                return False
        if current.is_end:
            return True
        return False

    def startswith(self, prefix):
        current = self
        for char in prefix:
            if char in current.children:
                current = current.children[char]
            else:
                return False
        return True

    def collect_words(self, prefix=""):
        # Recursive: each call returns every stored word reachable from this node,
        # prefixed by the path used to get here.
        results = []
        if self.is_end:
            results.append(prefix)
        for char, child in self.children.items():
            results.extend(child.collect_words(prefix + char))
        return results
