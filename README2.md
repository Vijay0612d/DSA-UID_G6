🌐 NexSearch: AI-Powered Wikipedia Search & Ranking System
 🚀 Overview
**NexSearch** is a sophisticated mini search engine that bridges the gap between live web data and classical Information Retrieval (IR) algorithms. It fetches real-time data from Wikipedia, indexes it on the fly, and uses mathematical ranking models to provide the most relevant knowledge to the user.

 🎯 Key Features
* 🔍 **Live Wikipedia Integration**: Fetches full article content and images via Wikipedia's API.
* 🧠 **TF-IDF Ranking**: Uses Term Frequency-Inverse Document Frequency to determine relevance.
* ⌨️ **Smart Autocomplete**: Powered by a Trie Data Structure for lightning-fast query suggestions.
* ⚡ **In-Memory Caching**: Stores previous search results to provide instant responses for repeated queries.
* ✨ **Dream Mode**: A high-end visual UI toggle that transforms results into a "living universe" starfield.
* 📊 **Live Index Stats**: Real-time tracking of documents indexed and cache size.

 🧠 How It Works
1.  **Query Input**: User types a query (assisted by the **Trie-based autocomplete**).
2.  **Fetch & Scrape**: The system uses `requests` and `BeautifulSoup` to pull clean text and images from Wikipedia.
3.  **Indexing**: The content is tokenized and added to an **Inverted Index**.
4.  **Mathematical Ranking**: The **TF-IDF algorithm** calculates a score for every document based on the query terms.
5.  **Result Delivery**: The top 5 ranked results are displayed with snippets, images, and relevance scores.

 🏗️ Tech Stack
* 🐍 **Python (Flask)**: Backend logic and API routing.
* 🥣 **BeautifulSoup4**: Web scraping and content cleaning.
* 🌐 **HTML5, CSS3, JavaScript**: Responsive frontend with canvas animations.
* 🧪 **Mathematics**: Logarithmic IDF scaling and vector-space scoring.

<img width="1600" height="876" alt="WhatsApp Image 2026-05-06 at 10 13 42 PM" src="https://github.com/user-attachments/assets/ff19cc4a-9b30-45fb-86b2-5e794fe8c2d9" />
<img width="1543" height="1146" alt="WhatsApp Image 2026-05-06 at 10 23 37 PM" src="https://github.com/user-attachments/assets/eabe74e4-a451-4cbf-b3ab-18e021cf750b" />
<img width="1600" height="861" alt="WhatsApp Image 2026-05-06 at 10 23 57 PM" src="https://github.com/user-attachments/assets/8960c084-23ed-4035-bf4b-a925dd7b7a0c" />
<img width="1600" height="536" alt="WhatsApp Image 2026-05-06 at 10 24 16 PM" src="https://github.com/user-attachments/assets/51260268-2e27-423f-a243-a0b06a3f0b5a" />


 📂 Project Structure
```text
NexSearch/
├── app.py              # Flask server, NLP logic, & Search Algorithms
├── templates/
│   └── index.html      # UI with Canvas particles & Dream Mode logic
└── README.md           # Project documentation


 🧮 Algorithms Used in NexSearch

 🔹 1. Trie Data Structure (Prefix Tree)
Used for the **Autocomplete** feature. It stores the `SEED_TOPICS` and previously searched terms in a tree format where each node represents a character.
* **Purpose**: Allows $O(L)$ time complexity for lookups (where $L$ is the length of the prefix), making suggestions feel instantaneous.

 🔹 2. Inverted Indexing
Instead of searching through every document one by one, the system builds a map of **Words → Document IDs**.
* **Purpose**: Dramatically speeds up the search process by immediately identifying which Wikipedia pages contain the user's keywords.

 🔹 3. TF-IDF (Term Frequency-Inverse Document Frequency)
This is the "brain" of the ranking system. It calculates weights based on two factors:
1.  **TF (Term Frequency)**: How often a word appears in a specific document.
2.  **IDF (Inverse Document Frequency)**: How unique a word is across the entire collection of documents.
* **Formula**: $$Score = TF \times \log\left(\frac{N+1}{df+1}\right)$$
* **Purpose**: Ensures that common words (like "the") don't drown out important technical terms (like "Quantum").

 🔹 4. Tokenization & RegEx Cleaning
Uses Regular Expressions (`re`) to strip Wikipedia's citation brackets `[1]` and non-alphabetic characters.
* **Purpose**: Normalizes data so that "Python" and "python!" are treated as the same keyword.

 🔹 5. Caching Algorithm
A simple **Dictionary-based Lookup** that stores the results of expensive API calls.
* **Purpose**: Reduces network latency and avoids hitting Wikipedia's rate limits for popular searches.

 📈 Advantages & Limitations
* ✅ **Advantages**: Real-time data, scientifically accurate ranking, highly interactive UI, and zero-database setup (fully in-memory).
* ⚠️ **Limitations**: In-memory data is lost when the server restarts; limited to Wikipedia's data structure; lacks deep semantic understanding (uses keyword matching rather than AI embeddings).

 🔮 Future Scope
* **Persistent Storage**: Adding MongoDB or SQLite to keep the index across restarts.
* **Neural Search**: Integrating BERT or Sentence-Transformers for semantic "meaning-based" searching.
* **Multi-Source**: Expanding beyond Wikipedia to include news sites or academic journals.
