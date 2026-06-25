import streamlit as st
import pickle
import pandas as pd
#import requests

def fetch_poster(movie_id):
    ppath = movies[movies['movie_id']==movie_id]['poster_path'].values[0]
    return "https://image.tmdb.org/t/p/w500/" + ppath

def fetch_movie_link(movie_id):
    return f"https://www.themoviedb.org/movie/{movie_id}"


def recommend(movie):
    movie_index = movies[movies['title']==movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]
    
    recommended_movies = []
    recommended_movies_posters = []
    recommended_movies_links = []

    for i in movies_list:
        movie_serial = i[0]
        movie_id = movies.iloc[movie_serial]['movie_id']
        recommended_movies_posters.append(fetch_poster(movie_id))
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_links.append(fetch_movie_link(movie_id))


    return recommended_movies, recommended_movies_posters, recommended_movies_links


movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('Movie Recommender System')

selected_movie_name = st.selectbox('Choose a movie', movies['title'].values)

if st.button('Recommend'):
    names, posters, links = recommend(selected_movie_name)
    
    cols = st.columns(5)

    for i, col in enumerate(cols):
        with col:
            st.text(names[i])
            # st.image(posters[0])
            st.markdown(
                f"""
                <a href = "{links[i]}" target="_blank">
                    <img src="{posters[i]}" width="500">
                </a>       
                """,
                unsafe_allow_html=True
            )
    