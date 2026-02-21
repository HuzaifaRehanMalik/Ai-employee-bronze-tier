from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
import shutil
import time

BASE_DIR = Path(__file__).resolve().parent.parent
VAULT_PATH = BASE_DIR / "Ai-employee-vault"

INBOX = VAULT_PATH / "Inbox"
NEEDS_ACTION = VAULT_PATH / "Needs_Action"

class DropHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        source = Path(event.src_path)
        destination = NEEDS_ACTION / source.name

        shutil.move(str(source), str(destination))
        print(f"Moved {source.name} to Needs_Action")

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(DropHandler(), str(INBOX), recursive=False)
    observer.start()

    print("Watcher running...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
