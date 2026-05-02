import os

OUTPUT_FILE = "all_code.txt"
EXCLUDE_FOLDERS = {".git", "__pycache__", "venv", "node_modules"}

with open(OUTPUT_FILE, "w", encoding="utf-8") as outfile:
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_FOLDERS]

        for file in files:
            if file.endswith((".py", ".js", ".ts", ".json", ".html", ".css")):
                filepath = os.path.join(root, file)

                outfile.write(f"\n\n===== FILE: {filepath} =====\n\n")

                try:
                    with open(filepath, "r", encoding="utf-8") as infile:
                        outfile.write(infile.read())
                except:
                    outfile.write("[Cannot read file]\n")