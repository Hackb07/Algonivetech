import requests, zipfile, io

def download_movielens():
    url = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
    print("Downloading MovieLens dataset...")

    r = requests.get(url)
    if r.status_code == 200:
        z = zipfile.ZipFile(io.BytesIO(r.content))
        z.extractall("dataset")
        print("Dataset ready in /dataset/")
    else:
        print("Download failed.")

if __name__ == "__main__":
    download_movielens()
