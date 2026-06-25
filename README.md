# Movie Recommender System

A content-based movie recommendation system built using NLP techniques, cosine similarity, and the TMDB dataset.

## Project Overview

This project recommends movies similar to a selected title by analyzing genres, cast, crew, keywords, and movie overviews. The processed text features are vectorized and compared using cosine similarity to generate recommendations.

## Features

* Content-based recommendation engine
* NLP preprocessing and feature engineering
* CountVectorizer-based vectorization
* Cosine similarity computation
* Interactive Streamlit web application
* Movie poster retrieval using TMDB API

## Tech Stack

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* TMDB API

## Project Structure

```text
app.py
movie_dict.pkl
requirements.txt
```
Note: similarity.pkl is excluded from the repository due to GitHub file size limits. Generate it by running the training notebook.

## Installation

```bash
git clone https://github.com/yourusername/movie-recommender-system.git

cd movie-recommender-system

pip install -r requirements.txt

streamlit run app.py
```

## Dataset

TMDB 5000 Movies Dataset

## Environment Variables

Create a `.env` file and add:

```text
TMDB_API_KEY=your_tmdb_api_key
```


