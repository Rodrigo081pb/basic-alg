"""
Problem 5: Trie implementation and suffix search
Algorithm: Trie (Prefix Tree)

Design:
- Uses a Trie data structure for efficient prefix and suffix search.
- Each node contains a dictionary of children and a flag for end of word.
- Time Complexity: O(N) for insert and search, where N is the length of the word/prefix.
- Space Complexity: O(N*M), N = number of words, M = average length.
"""
class TrieNode:
	def __init__(self):
		self.children = {}
		self.is_end_of_word = False
    
	def insert(self, char):
		if char not in self.children:
			self.children[char] = TrieNode()
		# Não retorna nada, apenas insere
    
	def suffixes(self, suffix = ''):
		results = []
		if self.is_end_of_word and suffix:
			results.append(suffix)
		for char, node in self.children.items():
			results.extend(node.suffixes(suffix + char))
		return results

class Trie:
	def __init__(self):
		self.root = TrieNode()

	def insert(self, word):
		node = self.root
		for char in word:
			node.insert(char)
			node = node.children[char]
		node.is_end_of_word = True

	def find(self, prefix):
		node = self.root
		for char in prefix:
			if char in node.children:
				node = node.children[char]
			else:
				return None
		return node
"""
# Test cases (including edge cases)
trie = Trie()
words = ["apple", "app", "apricot", "banana", "band", "bandana"]
for word in words:
	trie.insert(word)

# Normal case
node = trie.find("app")
print(node.suffixes() if node else [])  # Should print suffixes for "app"
# Edge cases
node = trie.find("")
print(node.suffixes() if node else [])  # Empty prefix, should print all suffixes
node = trie.find("xyz")
print(node.suffixes() if node else [])  # Non-existent prefix, should print []
"""
