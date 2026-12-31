
import os
import requests
import subprocess
from pathlib import Path

API_KEY = os.environ["PIXABAY_API_KEY"]
OUTPUT = Path("videos")
OUTPUT.mkdir(exist_ok=True)

SCENES = [
    "Tokyo city night skyline",
    "city blackout dark street",
    "traffic lights city",
    "convenience store interior",
    "hospital corridor"
]

def get_video(query, number):
    print(f"Searching: {query}")

    response = requests.get(
        "https://pixabay.com/api/videos/",
        params={
            "key": API_KEY,
            "q": query,
            "video_type": "film",
            "per_page": 10,
            "safesearch": "true"
        },
        timeout=30
    )
    response.raise_for_status()

    hits = response.json().get("hits", [])
    if not hits:
        print(f"No videos found: {query}")
        return None

    video = hits[0]["videos"].get("medium") or hits[0]["videos"].get("small")
    if not video:
        return None

    url = video["url"]
    path = OUTPUT / f"scene_{number}.mp4"

    data = requests.get(url, timeout=60)
    data.raise_for_status()
    path.write_bytes(data.content)

    print(f"Downloaded: {path}")
    return path

def main():
    if not API_KEY:
        raise RuntimeError("PIXABAY_API_KEY is missing")

    for number, query in enumerate(SCENES, start=1):
        try:
            get_video(query, number)
        except Exception as error:
            print(f"Error: {query}: {error}")

    print("Footage download finished.")

if __name__ == "__main__":
    main()
