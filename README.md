1. Trie

* A Trie is a tree-like data structure used to store words character by character.
* It is mainly used for autocomplete, spell checking, and dictionary searching.
* Each node represents a character, and paths form complete words.
* Searching a word takes time proportional to the word length.
    Complexity: O(L) where L = length of word.
* Example: Searching "apple" in a Trie checks one character at a time: a → p → p → l → e.


2. Inverted Index

* An Inverted Index maps words to the documents containing them.
* It is widely used in search engines like Google.
* Instead of scanning all documents, it directly finds relevant documents using keywords.
* Query searching becomes very fast because word locations are pre-stored.
* Example:
    "AI" → [Doc1, Doc3, Doc7]



3. TF-IDF

* TF-IDF stands for Term Frequency – Inverse Document Frequency.
* It measures how important a word is in a document compared to all documents.
* Frequently occurring words in one document get higher scores.
* Common words like “the”, “is”, “and” receive low importance.
* Used for ranking search results and text relevance analysis.



4. DFS (Depth First Search)

* DFS is a graph/tree traversal algorithm.
* It explores one branch deeply before backtracking.
* Implemented using recursion or a stack.
* In Tries, DFS helps collect all possible autocomplete suggestions.
* Complexity depends on visited nodes: O(nodes visited).



5. Hash Map

* A Hash Map stores data as key–value pairs.
* It provides extremely fast lookup, insertion, and deletion.
* Uses a hash function to calculate storage positions.
* Average lookup complexity is O(1).
* Example:
    "apple" → 15 (frequency count)



6. Memoization

* Memoization is an optimization technique used in dynamic programming.
* It stores results of expensive computations for reuse.
* Prevents recalculating the same query multiple times.
* Greatly improves performance in repeated operations.
* Cache hits usually work in O(1) time.



7. Timsort

* Timsort is a hybrid sorting algorithm used in Python.
* It combines Merge Sort and Insertion Sort.
* Very efficient for partially sorted data.
* Stable sorting algorithm (maintains equal element order).
* Time Complexity: O(n log n) in worst case.



8. Regex (Regular Expressions)

* Regex is a pattern-matching technique for text processing.
* Used for tokenization, validation, and cleaning text data.
* Helps identify emails, phone numbers, keywords, etc.
* Powerful for preprocessing search queries and NLP tasks.
* Complexity depends on text length and pattern used.



9. Hash Set

* A Hash Set stores only unique values.
* Used to quickly check whether an item already exists.
* Prevents duplicate documents or repeated entries.
* Internally uses hashing similar to Hash Maps.
* Average operations like search/add/remove work in O(1) time.
