import cv2 
import os
from datetime import datetime

# --- CONFIG ---
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "config" / "settings.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    config = json.load(f)

camera_ip = config["camera"]["ip"]
camera_user = config["camera"]["username"]
camera_password = config["camera"]["password"]
stream_path = config["camera"]["stream_path"]


RTSP_URL = f"rtsp://{camera_user}:{camera_password}@{camera_ip}/{stream_path}"
BASE_DIR = os.path.expanduser('~/acquario-ai/data/snapshots')

# --- FUNZIONE ---
def take_snapshot():
    # Cartella del giorno
    today = datetime.now().strftime('%Y-%m-%d')
    save_dir = os.path.join(BASE_DIR, today)
    os.makedirs(save_dir, exist_ok=True)

    # Nome file con timestamp
    timestamp = datetime.now().strftime('%H-%M-%S')
    filename = f'snap_{timestamp}.jpg'
    filepath = os.path.join(save_dir, filename)

    # Cattura frame
    cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)
    ret, frame = cap.read()
    cap.release()

    if ret:
        cv2.imwrite(filepath, frame)
        print(f"[OK] Snapshot salvato: {filepath}")
        return filepath
    else:
        print("[ERRORE] Impossibile catturare il frame")
        return None

if __name__ == '__main__':
    take_snapshot()
