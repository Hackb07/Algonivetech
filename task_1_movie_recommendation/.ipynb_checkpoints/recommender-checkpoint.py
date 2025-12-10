import pandas as pd
from difflib import get_close_matches
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("dataset/ml-latest-small/movies.csv")
movies["title_lower"] = movies["title"].str.lower()
movies["genres"] = movies["genres"].fillna("")

tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(movies["genres"])
similarity = cosine_similarity(tfidf_matrix)

title_to_index = pd.Series(movies.index, index=movies["title_lower"])

def clean(text):
    return text.lower().strip()

def find_best_title(user_input):
    user_input = clean(user_input)
    all_titles = movies["title_lower"].tolist()
    match = get_close_matches(user_input, all_titles, n=1, cutoff=0.3)
    return match[0] if match else None

def recommend(movie_name, top_n=10):
    best_match = find_best_title(movie_name)

    if not best_match:
        return [f"No match found for '{movie_name}'. Try another movie."]

    idx = title_to_index[best_match]
    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:top_n+1]

    movie_indices = [x[0] for x in sim_scores]
    result = movies["title"].iloc[movie_indices].tolist()
    result.insert(0, f"Showing results for: {movies.loc[idx, 'title']}")

    return result
