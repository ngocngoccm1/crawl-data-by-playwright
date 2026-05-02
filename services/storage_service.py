import json
import os


class StorageService:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = []

        if os.path.exists(file_path):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
            except:
                self.data = []

    def add(self, product):
        self.data.append(product)

        # 🔥 save realtime
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def deduplicate(self):
        seen = set()
        new = []

        for item in self.data:
            link = item.get("link")
            if link and link not in seen:
                seen.add(link)
                new.append(item)

        self.data = new

    def save_all(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)