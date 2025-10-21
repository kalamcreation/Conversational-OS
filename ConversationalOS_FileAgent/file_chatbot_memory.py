import os

# ---- Utility Functions ----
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

# ---- Chatbot with Memory ----
def file_chatbot_memory():
    print("🤖 Smart File Assistant (with memory)")
    print("💬 Commands: list, count pdf, delete <file>, repeat, exit\n")

    last_command = None

    while True:
        user_input = input("🧑 You: ").lower().strip()

        if user_input in ["exit", "quit"]:
            print("🤖 Bot: Goodbye! 👋")
            break

        # Repeat last command
        if user_input in ["repeat", "again", "same"]:
            if last_command:
                print(f"🤖 Bot (repeating '{last_command}'):")
                user_input = last_command
            else:
                print("🤖 Bot: No previous command to repeat.")
                continue

        # --- File Operations ---
        if "list" in user_input:
            response = list_files(".")
        elif "pdf" in user_input or "count" in user_input:
            response = count_files_by_type(".", ".pdf")
        elif "delete" in user_input:
            filename = user_input.replace("delete", "").strip()
            response = delete_file(".", filename)
        else:
            response = "🤖 Bot: Try commands like 'list files', 'count pdf', or 'delete <filename>'."

        # Save last command in memory
        last_command = user_input
        print("🤖 Bot:", response, "\n")

if __name__ == "__main__":
    file_chatbot_memory()
