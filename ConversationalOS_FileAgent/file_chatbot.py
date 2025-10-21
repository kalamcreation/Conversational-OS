import os

def list_files(path="."):
    try:
        files = os.listdir(path)
        return "\n".join(files) if files else "No files found."
    except Exception as e:
        return f"❌ Error: {e}"

def count_files_by_type(path=".", extension=".pdf"):
    try:
        files = [f for f in os.listdir(path) if f.lower().endswith(extension.lower())]
        return f"📄 Found {len(files)} {extension.upper()} files."
    except Exception as e:
        return f"❌ Error: {e}"

def delete_file(path, filename):
    try:
        file_path = os.path.join(path, filename)
        if os.path.exists(file_path):
            os.remove(file_path)
            return f"🗑️ Deleted file: {filename}"
        else:
            return "❌ File not found."
    except Exception as e:
        return f"❌ Error: {e}"

def file_chatbot():
    print("🤖 File Assistant ready! Type 'exit' to quit.\n")

    while True:
        user_input = input("🧑 You: ").lower()

        if user_input in ["exit", "quit"]:
            print("🤖 Bot: Goodbye! 👋")
            break

        elif "list" in user_input:
            print("🤖 Bot:\n" + list_files("."))

        elif "pdf" in user_input or "count" in user_input:
            print("🤖 Bot: " + count_files_by_type(".", ".pdf"))

        elif "delete" in user_input:
            filename = user_input.replace("delete", "").strip()
            print("🤖 Bot: " + delete_file(".", filename))

        else:
            print("🤖 Bot: I can help you list, count, or delete files.")

if __name__ == "__main__":
    file_chatbot()
