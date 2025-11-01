import os
import requests
from bs4 import BeautifulSoup

def search_book(query):
    base_url = "https://www.gutenberg.org/ebooks/search/?query="
    url = base_url + "+".join(query.split())
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select(".booklink")
    if not books:
        print("📕 No books found.")
        return

    print("\n🔎 Search results:\n")
    for i, book in enumerate(books[:5], 1):
        title = book.select_one(".title").text.strip()
        author = book.select_one(".subtitle").text.strip() if book.select_one(".subtitle") else "Unknown"
        link = "https://www.gutenberg.org" + book.find("a")["href"]
        print(f"{i}. {title}\n   👤 {author}\n   🔗 {link}\n")

    choice = input("👉 Pick a number to download: ").strip()
    if not choice.isdigit():
        return

    idx = int(choice) - 1
    if idx < 0 or idx >= len(books[:5]):
        print("❌ Invalid choice.")
        return

    book_url = "https://www.gutenberg.org" + books[idx].find("a")["href"]
    download_book(book_url)


def download_book(book_url):
    os.makedirs("Books", exist_ok=True)
    response = requests.get(book_url)
    soup = BeautifulSoup(response.text, "html.parser")

    # get all file links
    links = soup.select("table.files a[href]")
    if not links:
        print("⚠️ No downloadable links found.")
        return

    valid_formats = [".txt", ".epub", ".epub.noimages", ".htm", ".html"]
    chosen_link = None

    for link in links:
        href = link["href"]
        # skip weird .images folders
        if ".images" in href:
            continue
        if any(href.endswith(ext) for ext in valid_formats):
            chosen_link = href if href.startswith("http") else "https://www.gutenberg.org" + href
            break

    if not chosen_link:
        print("⚠️ No valid book format found.")
        return

    filename = chosen_link.split("/")[-1]
    file_path = os.path.join("Books", filename)

    print(f"\n⬇️ Downloading: {filename}")
    r = requests.get(chosen_link, stream=True)
    total = int(r.headers.get("content-length", 0))
    downloaded = 0

    with open(file_path, "wb") as f:
        for chunk in r.iter_content(1024):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
                done = int(30 * downloaded / total) if total else 0
                print(f"\r📦 [{'█'*done}{'.'*(30-done)}]", end="")

    print(f"\n✅ Saved: {file_path}")

    # auto-convert HTML to TXT for reading
    if file_path.endswith(".html") or file_path.endswith(".htm"):
        convert_html_to_txt(file_path)


def convert_html_to_txt(filepath):
    from bs4 import BeautifulSoup
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        soup = BeautifulSoup(f, "html.parser")
        text = soup.get_text(separator="\n")
    outpath = os.path.splitext(filepath)[0] + ".txt"
    with open(outpath, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"📘 Converted HTML → TXT: {outpath}")


if __name__ == "__main__":
    try:
        query = input("📚 Enter book title or author: ")
        search_book(query)
    except KeyboardInterrupt:
        print("\nBye 👋")
