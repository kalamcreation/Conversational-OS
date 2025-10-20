import os
import shutil

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Scripts": [".py", ".js", ".html", ".css"]
}

def organize_folder(folder_path):
    print(f"📁 Organizing: {folder_path}")
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isdir(file_path):
            continue

        name, ext = os.path.splitext(filename)
        moved = False

        for category, extensions in FILE_CATEGORIES.items():
            if ext.lower() in extensions:
                category_path = os.path.join(folder_path, category)
                os.makedirs(category_path, exist_ok=True)
                shutil.move(file_path, os.path.join(category_path, filename))
                print(f"✅ Moved {filename} → {category}/")
                moved = True
                break

        if not moved:
            others_path = os.path.join(folder_path, "Others")
            os.makedirs(others_path, exist_ok=True)
            shutil.move(file_path, os.path.join(others_path, filename))
            print(f"⚙️  Moved {filename} → Others/")

    print("\n🎉 Folder organization complete!")

if __name__ == "__main__":
    folder_input = input("Enter folder path to organize: ").strip('"')
    if os.path.exists(folder_input):
        organize_folder(folder_input)
    else:
        print("❌ Folder not found!")
