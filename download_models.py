import os
import urllib.request

MODEL_DIR = "model"

urls = {
    "colorization_deploy_v2.prototxt": "https://storage.openvinotoolkit.org/repositories/datumaro/models/colorization/colorization_deploy_v2.prototxt",
    "colorization_release_v2.caffemodel": "https://storage.openvinotoolkit.org/repositories/datumaro/models/colorization/colorization_release_v2.caffemodel",
    "pts_in_hull.npy": "https://storage.openvinotoolkit.org/repositories/datumaro/models/colorization/pts_in_hull.npy"
}

def download_file(url, filepath):
    if os.path.exists(filepath):
        print(f"[{filepath}] already exists, skipping download.")
        return
    print(f"Downloading {url} to {filepath}...")
    
    # Custom progress reporter
    def reporthook(count, block_size, total_size):
        if count == 0:
            return
        percent = int(count * block_size * 100 / total_size)
        if percent % 10 == 0:
            print(f"Progress: {percent}%", end="\r")

    try:
        urllib.request.urlretrieve(url, filepath, reporthook)
        print(f"\nSuccessfully downloaded {filepath}.")
    except Exception as e:
        print(f"\nFailed to download {filepath}: {e}")

if __name__ == "__main__":
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)

    for filename, url in urls.items():
        filepath = os.path.join(MODEL_DIR, filename)
        download_file(url, filepath)
    
    print("All models downloaded and ready.")
