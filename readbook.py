import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def list_books():
    folder = "Books"
    if not os.path.exists(folder):
        print("📁 No 'Books/' folder found. Download a book first!")
        return []
    files = [f for f in os.listdir(folder) if f.endswith(".txt")]
    if not files:
        print("😕 No .txt books found in Books/")
        return []
    print("\n📚 Available books:\n")
    for i, f in enumerate(files, 1):
        print(f"{i}. {f}")
    return files

def read_book(filepath):
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    page_size = 25  # lines per screen
    total_pages = (len(lines) + page_size - 1) // page_size
    page = 0

    while True:
        clear_screen()
        print(f"📖 {os.path.basename(filepath)} — Page {page + 1}/{total_pages}")
        print("="*50)
        print("".join(lines[page * page_size:(page + 1) * page_size]))
        print("="*50)
        print("⬅️ [p] prev | [n] next | [q] quit")
        cmd = input("👉 ").strip().lower()
        if cmd == "n" and page < total_pages - 1:
            page += 1
        elif cmd == "p" and page > 0:
            page -= 1
        elif cmd == "q":
            break
        else:
            continue

if __name__ == "__main__":
    files = list_books()
    if not files:
        exit()
    choice = input("\n👉 Choose a number to read: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(files):
        read_book(os.path.join("Books", files[int(choice) - 1]))
    else:
        print("❌ Invalid choice.")
