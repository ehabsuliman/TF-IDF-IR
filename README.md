cat > README.md << 'EOF'
# 🧠 TF-IDF Document Similarity Search (VSM)

This project implements a simple **Vector Space Model (VSM)** search engine using  
`CountVectorizer`, `TfidfTransformer`, and **cosine similarity** from scikit-learn.  
It ranks text documents by their relevance to a user query.

---

## 📂 Project Structure
TF-IDF-Project/
├── docs/ # Folder containing 15 .txt documents
│ ├── doc1.txt
│ ├── doc2.txt
│ └── ...
├── vectorize_utils.py # Helper module for CountVectorizer & TfidfTransformer
├── TF-IDF.ipynb # Main notebook (loads docs, computes similarity)
└── README.md # Project documentation


---

## ⚙️ Features
✅ Loads all `.txt` files from a folder dynamically  
✅ Converts documents into **Count** and **TF-IDF** matrices  
✅ Computes **cosine similarity** between each document and a query  
✅ Displays **top-k most relevant documents**  
✅ Includes **visualizations** (bar chart & heatmap) for similarity results  

---

## 🧩 How It Works
1. The program loads all `.txt` files in the `docs/` folder.  
2. Each document is vectorized using **CountVectorizer**.  
3. The vectors are transformed into **TF-IDF weights** using `TfidfTransformer`.  
4. The query is treated as a new document and compared against all others using cosine similarity.  
5. The top 5 most relevant documents are returned, sorted by similarity score.

---

## 🧮 Example Output
| Document Path | Cosine Similarity |
|----------------|------------------|
| docs/doc1.txt  | 0.24 |
| docs/doc10.txt | 0.21 |
| docs/doc8.txt  | 0.18 |
| docs/doc14.txt | 0.17 |
| docs/doc2.txt  | 0.15 |

---

## 🧠 Visualization Example
**Heatmap of Cosine Similarities (Documents + Query)**  
Shows semantic relationships between all 15 documents and the query.

![Heatmap Example]([images/heatmap.png](https://github.com/ehabsuliman/TF-IDF-IR/blob/main/images/Screenshot%202025-11-10%20at%2019.19.39.png))

---

## 🚀 Usage
```bash
# 1️⃣ Install dependencies
pip install scikit-learn pandas matplotlib seaborn

# 2️⃣ Run the notebook or script
python TF-IDF.ipynb



---

✅ After running this:
- A file named **`README.md`** will be created.
- It will contain the full formatted Markdown content.
- You’ll see it instantly appear in your GitHub repo once you commit & push.

---

### 🧱 Then commit & push it:

```bash
git add README.md
git commit -m "Add project README with description, structure, and usage"
git push

