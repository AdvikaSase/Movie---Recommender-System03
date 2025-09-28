import streamlit as st
import pickle
import pandas as pd
import requests

# ----------------------------
# Helper function to fetch poster
# ----------------------------
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        data = requests.get(url, verify=False, timeout=10).json()  # 👈 verify=False
    except Exception as e:
        print("Error fetching poster:", e)
        return "https://via.placeholder.com/500x750.png?text=No+Image"

    poster_path = data.get('poster_path')
    if poster_path:
        return "https://image.tmdb.org/t/p/w500/" + poster_path
    else:
        return "https://via.placeholder.com/500x750.png?text=No+Image"

# ----------------------------
# Recommend function
# ----------------------------
def recommend(movie):
    # find index of selected movie
    index = movies[movies['title'] == movie].index[0]
    distances = similarity[index]

    # get top 5 most similar (skip itself at [0])
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movie_names = []
    recommended_movie_posters = []
    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_names.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movie_id))

    return recommended_movie_names, recommended_movie_posters

# ----------------------------
# Load preprocessed data
# ----------------------------
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# ----------------------------
# Streamlit UI
# ----------------------------
st.title("🎬 Movie Recommender System")

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movies['title'].values
)

if st.button("Recommend"):
    names, posters = recommend(selected_movie)

    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster)
