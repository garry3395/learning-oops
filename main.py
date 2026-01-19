from pathlib import Path
from datetime import datetime

def readfielandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1} : {item}")

# 🟢 Create a new file
def createfile():
    try:
        readfielandfolder()
        name = input("Enter new file name: ")
        p = Path(name)
        if not p.exists():
            data = input("What do you want to write in this file? ")
            p.write_text(data)
            print("✅ File created successfully")
        else:
            print("❌ File already exists")
    except Exception as err:
        print(f"Error: {err}")

# 📖 Read a file
def readfile():
    try:
        readfielandfolder()
        name = input("Which file do you want to read? ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("📄 File content:\n")
            print(p.read_text())
        else:
            print("❌ File does not exist")
    except Exception as err:
        print(f"Error: {err}")

# ✏️ Update a file
def updatefile():
    try:
        readfielandfolder()
        name = input("Which file do you want to update? ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("1 → Rename file")
            print("2 → Overwrite file content")
            print("3 → Append content")
            res = int(input("Choose option: "))

            if res == 1:
                new_name = input("Enter new file name: ")
                p.rename(Path(new_name))
                print("✅ File renamed")

            elif res == 2:
                data = input("Enter new content (overwrite): ")
                p.write_text(data)
                print("✅ File overwritten")

            elif res == 3:
                data = input("Enter content to append: ")
                with p.open("a") as fs:
                    fs.write(" " + data)
                print("✅ Content appended")
        else:
            print("❌ File does not exist")
    except Exception as err:
        print(f"Error: {err}")

# 🗑️ Delete a file (Recycle Bin style)
def deletefile():
    try:
        readfielandfolder()
        name = input("Which file do you want to delete? ")
        p = Path(name)
        trash = Path("trash")
        trash.mkdir(exist_ok=True)

        if p.exists() and p.is_file():
            p.rename(trash / p.name)   # Move to trash instead of permanent delete
            print("♻️ File moved to trash")
        else:
            print("❌ No such file exists")
    except Exception as err:
        print(f"Error: {err}")

# 🔍 Search files/folders by keyword
def searchfile():
    keyword = input("Enter keyword to search: ")
    for item in Path('').rglob('*'):
        if keyword.lower() in item.name.lower():
            print(item)

# 📂 List files by extension
def list_by_extension():
    ext = input("Enter extension (e.g. txt, py, csv): ")
    for item in Path('').rglob(f'*.{ext}'):
        print(item)

# 📏 Show file sizes
def show_files_with_size():
    for item in Path('').rglob('*'):
        if item.is_file():
            print(f"{item} - {item.stat().st_size} bytes")

# 📁 Create a folder
def createfolder():
    name = input("Enter folder name: ")
    p = Path(name)
    if not p.exists():
        p.mkdir()
        print("✅ Folder created")
    else:
        print("❌ Folder already exists")

# 📤 Copy/Move file
def copyfile():
    src = Path(input("Enter source file: "))
    dest = Path(input("Enter destination path: "))
    if src.exists() and src.is_file():
        dest.write_text(src.read_text())
        print("✅ File copied successfully")
    else:
        print("❌ Source file does not exist")

def fileinfo():
    name = input("Enter file name: ")
    p = Path(name)
    if p.exists() and p.is_file():
        stats = p.stat()
        created = datetime.fromtimestamp(stats.st_ctime).strftime("%Y-%m-%d %H:%M:%S")
        modified = datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S")

        print("📊 File Info:")
        print("Size:", stats.st_size, "bytes")
        print("Created:", created)
        print("Modified:", modified)
    else:
        print("❌ File does not exist")

# 🏠 Menu System
def main():
    
    print("1 → Create file")
    print("2 → Read file")
    print("3 → Update file")
    print("4 → Delete file (move to trash)")
    print("5 → Search file/folder")
    print("6 → List files by extension")
    print("7 → Show file sizes")
    print("8 → Create folder")
    print("9 → Copy file")
    print("10 → Show file info")

    choice = int(input("\nEnter your choice: "))

    if choice == 1: createfile()
    elif choice == 2: readfile()
    elif choice == 3: updatefile()
    elif choice == 4: deletefile()
    elif choice == 5: searchfile()
    elif choice == 6: list_by_extension()
    elif choice == 7: show_files_with_size()
    elif choice == 8: createfolder()
    elif choice == 9: copyfile()
    elif choice == 10: fileinfo()
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()
