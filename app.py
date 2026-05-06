from flask import Flask, render_template, request, jsonify
import requests
from bs4 import BeautifulSoup
import re
import math
 
app = Flask(__name__)
 
# ---------------------------
# DATA STRUCTURES
# ---------------------------
documents = []
titles = []
urls = []
images = []           # store first image per doc for dream mode
inverted_index = {}   # word -> {doc_id: term_frequency}
cache = {}            # query -> results list
 
# ---------------------------
# TRIE (Autocomplete)
# ---------------------------
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
 
class Trie:
    def __init__(self):
        self.root = TrieNode()
 
    def insert(self, word):
        node = self.root
        for ch in word.lower():
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
 
    def _dfs(self, node, prefix, results, limit=10):
        if len(results) >= limit:
            return
        if node.is_end:
            results.append(prefix)
        for ch in sorted(node.children.keys()):
            self._dfs(node.children[ch], prefix + ch, results, limit)
 
    def autocomplete(self, prefix, limit=10):
        node = self.root
        for ch in prefix.lower():
            if ch not in node.children:
                return []
            node = node.children[ch]
        results = []
        self._dfs(node, prefix.lower(), results, limit)
        return results
 
trie = Trie()
 
SEED_TOPICS = [
    "artificial intelligence", "machine learning", "deep learning",
    "neural network", "natural language processing", "computer vision",
    "python programming", "flask framework", "data structures", "algorithms",
    "blockchain technology", "quantum computing", "climate change", "space exploration",
    "photosynthesis", "evolution", "democracy", "renaissance", "olympics",
    "black hole", "solar system", "internet history", "world war", "french revolution",
    "albert einstein", "isaac newton", "marie curie", "elon musk", "tesla",
    "cryptocurrency", "robotics", "cybersecurity", "augmented reality",
    "virtual reality", "internet of things", "cloud computing", "big data",
]
for topic in SEED_TOPICS:
    for word in topic.split():
        trie.insert(word)
    trie.insert(topic)
 
# ---------------------------
# HELPER FUNCTIONS
# ---------------------------
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                  '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}
 
def tokenize(text):
    return re.findall(r'\b[a-z]+\b', text.lower())
 
def fetch_wikipedia(query):
    """Fetch Wikipedia article for the query. Returns (title, summary, url, image_url)."""
    query_fmt = query.strip().replace(" ", "_")
    url = f"https://en.wikipedia.org/wiki/{query_fmt}"
    res = requests.get(url, headers=HEADERS, timeout=8)
    res.raise_for_status()
    soup = BeautifulSoup(res.text, 'html.parser')
 
    title_tag = soup.find('h1')
    title = title_tag.get_text() if title_tag else query
 
    content_div = soup.find(id="mw-content-text")
    paragraphs = content_div.find_all('p') if content_div else []
 
    cleaned = []
    for p in paragraphs:
        text = p.get_text().strip()
        if not text or "From Wikipedia" in text or text.startswith("Coordinates"):
            continue
        text = re.sub(r'\[.*?\]', '', text)
        if len(text) > 50:
            cleaned.append(text)
 
    full_text = " ".join(cleaned)
    summary = " ".join(full_text.split()[:250])
 
    # Try to find the first thumbnail image
    image_url = None
    thumb = soup.find('td', class_='infobox-image')
    if thumb:
        img = thumb.find('img')
        if img and img.get('src'):
            image_url = "https:" + img['src']
    if not image_url:
        img = soup.find('img', class_='mw-file-element')
        if img and img.get('src') and not img['src'].endswith('.svg'):
            image_url = "https:" + img['src']
 
    return title, summary, url, image_url
 
def fetch_related_topics(query, count=4):
    """Fetch related Wikipedia articles using the Wikipedia search API."""
    search_url = "https://en.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": count + 2,
        "format": "json",
        "utf8": 1
    }
    res = requests.get(search_url, params=params, headers=HEADERS, timeout=8)
    data = res.json()
    results = []
    seen_titles = set()
    for item in data.get("query", {}).get("search", []):
        t = item.get("title", "")
        if t.lower() == query.lower() or t in seen_titles:
            continue
        seen_titles.add(t)
        snippet = re.sub(r'<[^>]+>', '', item.get("snippet", ""))
        snippet = re.sub(r'\[.*?\]', '', snippet)
        wiki_url = f"https://en.wikipedia.org/wiki/{t.replace(' ', '_')}"
        results.append({
            "title": t,
            "summary": snippet + "...",
            "url": wiki_url,
            "image": None,
            "score": 0.0
        })
        if len(results) >= count:
            break
    return results
 
def add_document(title, summary, url, image_url=None):
    doc_id = len(documents)
    documents.append(summary)
    titles.append(title)
    urls.append(url)
    images.append(image_url)
 
    words = tokenize(summary)
    total = len(words) if words else 1
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
 
    for word, count in freq.items():
        tf = count / total
        if word not in inverted_index:
            inverted_index[word] = {}
        inverted_index[word][doc_id] = tf
 
    for word in tokenize(title):
        trie.insert(word)
    trie.insert(title.lower())
 
    return doc_id
 
def compute_tfidf(query_words):
    N = len(documents)
    if N == 0:
        return []
    scores = {}
    for word in query_words:
        if word not in inverted_index:
            continue
        df = len(inverted_index[word])
        idf = math.log((N + 1) / (df + 1)) + 1
        for doc_id, tf in inverted_index[word].items():
            scores[doc_id] = scores.get(doc_id, 0) + tf * idf
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return ranked
 
def search_engine(query, top_k=5):
    words = tokenize(query)
    ranked = compute_tfidf(words)
    results = []
    for doc_id, score in ranked[:top_k]:
        results.append({
            "title": titles[doc_id],
            "summary": documents[doc_id],
            "url": urls[doc_id],
            "image": images[doc_id],
            "score": round(score, 4)
        })
    return results
 
# ---------------------------
# FLASK ROUTES
# ---------------------------
@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')
 
@app.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    query = (data.get('query', '') or '').strip()
    if not query:
        return jsonify({"error": "Empty query", "results": []})
 
    cache_key = query.lower()
    if cache_key in cache:
        return jsonify({"results": cache[cache_key], "cached": True, "query": query})
 
    results = []
    error = None
 
    try:
        # 1. Fetch the main Wikipedia article
        title, summary, url, image_url = fetch_wikipedia(query)
        add_document(title, summary, url, image_url)
 
        # 2. Get ranked results from index
        ranked = search_engine(query, top_k=5)
 
        # 3. If we have fewer than 5, fill with related pages via API
        if len(ranked) < 5:
            needed = 5 - len(ranked)
            related = fetch_related_topics(query, count=needed)
            # Add related docs to index too
            for r in related:
                try:
                    rt, rs, ru, ri = fetch_wikipedia(r['title'])
                    add_document(rt, rs, ru, ri)
                except Exception:
                    pass
            # Re-rank with all docs
            ranked = search_engine(query, top_k=5)
            # Supplement with API results if still < 5
            existing_titles = {r['title'] for r in ranked}
            for r in related:
                if len(ranked) >= 5:
                    break
                if r['title'] not in existing_titles:
                    ranked.append(r)
 
        results = ranked[:5]
        cache[cache_key] = results
 
    except requests.HTTPError as e:
        if e.response is not None and e.response.status_code == 404:
            # Try Wikipedia search API fallback
            try:
                related = fetch_related_topics(query, count=5)
                for r in related:
                    try:
                        rt, rs, ru, ri = fetch_wikipedia(r['title'])
                        add_document(rt, rs, ru, ri)
                    except Exception:
                        pass
                ranked = search_engine(query, top_k=5)
                if ranked:
                    results = ranked
                else:
                    results = related[:5]
                cache[cache_key] = results
            except Exception as inner_e:
                error = f"No results found for '{query}'. Try a different keyword."
        else:
            error = "Wikipedia fetch failed. Please try again."
    except Exception as e:
        error = str(e) or "An unexpected error occurred."
 
    return jsonify({"results": results, "cached": False, "query": query, "error": error})
 
@app.route('/autocomplete')
def autocomplete():
    prefix = request.args.get('q', '').strip()
    if not prefix or len(prefix) < 2:
        return jsonify([])
    suggestions = trie.autocomplete(prefix, limit=10)
    return jsonify(suggestions)
 
@app.route('/stats')
def stats():
    return jsonify({
        "total_docs": len(documents),
        "index_size": len(inverted_index),
        "cache_size": len(cache)
    })
 
if __name__ == '__main__':
    app.run(debug=True)
