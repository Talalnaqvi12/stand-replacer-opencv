import csv
import os
# Step no 1 
# download thr image from csv file and store them into the first_image folder 
import requests
from urllib.parse import urlparse

CSV_FILE = "products_export.csv"
OUTPUT_DIR = "input"
os.makedirs(OUTPUT_DIR, exist_ok=True)

downloaded = 0

with open(CSV_FILE, mode="r", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Filter strictly for the very first image of each product
        if row.get("Image Position", "").strip() == "1":
            img_url = row.get("Image Src", "").strip()
            handle = row.get("Handle", "").strip()

            if not img_url or not handle:
                continue

            # Keep original file extension (.jpg, .png, .webp)
            path = urlparse(img_url).path
            ext = os.path.splitext(path)[1] or ".jpg"
            filename = f"{handle}{ext}"
            filepath = os.path.join(OUTPUT_DIR, filename)

            try:
                response = requests.get(img_url, timeout=15)
                response.raise_for_status()
                with open(filepath, "wb") as img_file:
                    img_file.write(response.content)
                downloaded += 1
                print(f"[{downloaded}] Saved: {filename}")
            except Exception as e:
                print(f"Failed for {handle}: {e}")

print(f"\nDone! Downloaded {downloaded} main product images to '{OUTPUT_DIR}/'.")