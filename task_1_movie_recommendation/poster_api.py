import requests

RAPIDAPI_KEY = "659bbefd76msh844369993f2edb6p1a644cjsn5cd383093dcf"
RAPIDAPI_HOST = "imdb8.p.rapidapi.com"

def get_movie_poster(title):
    url = "https://imdb8.p.rapidapi.com/title/find"

    query = {"q": title}
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST
    }

    response = requests.get(url, headers=headers, params=query).json()

    # Parse results
    if "results" in response and len(response["results"]) > 0:
        movie = response["results"][0]
        if "image" in movie and "url" in movie["image"]:
            return movie["image"]["url"]

    return None  # fallback
