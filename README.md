# 📚 BookFinder CLI

A minimal terminal tool to **search, download, and read public domain books** (like *Franz Kafka – The Metamorphosis*) straight from [Project Gutenberg](https://www.gutenberg.org).

---

## ⚙️ Features
- 🔍 Search books by title or author  
- ⬇️ Auto-downloads `.txt`, `.epub`, or `.html` formats  
- 🧠 Auto-converts HTML → TXT for reading  
- 📖 Built-in CLI reader with next/prev navigation  
- 💾 Stores everything neatly inside a `Books/` folder  

---

## 🚀 Installation
```bash
git clone https://github.com/<yourusername>/bookfinder-cli.git
cd bookfinder-cli
pip install -r requirements.txt




💻 Usage
Search & Download
python3 bookfinder.py


Read
python3 readbook.py



📸 Preview

📚 Enter book title or author: franz kafka

1. Metamorphosis
   👤 Franz Kafka
   🔗 https://www.gutenberg.org/ebooks/5200
👉 Pick a number to download: 1
⬇️ Downloading: 5200-h.htm
✅ Saved: Books/5200-h.htm
📘 Converted HTML → TXT: Books/5200-h.txt


python3 readbook.py


🐝 Author

**Stinger (Ayman Naghi)**  
🔗 [GitHub](https://github.com/aymanaghi) · [X (Twitter)](https://x.com/aymanaghi)


[![Banner](https://raw.githubusercontent.com/aymanaghi/bookfinder-cli/main/assets/banner.png)](https://github.com/aymanaghi/bookfinder-cli)
