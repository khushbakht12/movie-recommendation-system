import streamlit as st
import pickle
import pandas as pd
import requests


# PAGE CONFIGURATION

st.set_page_config(
    page_title="CineMatch | Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

#  CUSTOM CSS

st.markdown("""


<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #080808, #151515, #101820);
    color: white;
}

/* Remove top padding */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main Heading */
.main-title {
    text-align: center;
    font-size: 55px;
    font-weight: 900;
    color: #ffffff;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

.main-title span {
    color: #e50914;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #b3b3b3;
    margin-bottom: 35px;
}

/* Hero Section */
.hero {
    background: linear-gradient(120deg, #330000, #141414 65%, #242424);
    padding: 35px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #333333;
    margin-bottom: 30px;
}

.hero h2 {
    font-size: 30px;
    color: white;
    margin-bottom: 10px;
}

.hero p {
    font-size: 16px;
    color: #cccccc;
}

/* Selection Label */
label {
    color: white !important;
    font-weight: 600 !important;
}

/* Dropdown */
div[data-baseweb="select"] > div {
    background-color: #242424;
    border: 1px solid #555555;
    border-radius: 10px;
}

/* Button */
.stButton > button {
    background: linear-gradient(90deg, #e50914, #b20710);
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-size: 17px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #ff2934, #e50914);
    transform: scale(1.02);
    border: none;
    color: white;
}

/* Section Heading */
.section-title {
    font-size: 30px;
    font-weight: bold;
    color: white;
    margin-top: 40px;
    margin-bottom: 20px;
}

/* Movie Titles */
.movie-title {
    color: white;
    font-size: 16px;
    font-weight: 700;
    text-align: center;
    margin-top: 12px;
    min-height: 45px;
}

/* Movie Card */
.movie-card {
    background: #1c1c1c;
    padding: 12px;
    border-radius: 15px;
    border: 1px solid #333333;
    transition: 0.3s;
    text-align: center;
}

.movie-card:hover {
    transform: translateY(-8px);
    border: 1px solid #e50914;
    box-shadow: 0 8px 25px rgba(229, 9, 20, 0.2);
}

/* Footer */
.footer {
    text-align: center;
    color: #777777;
    margin-top: 60px;
    padding: 20px;
    border-top: 1px solid #333333;
}

</style>
""", unsafe_allow_html=True)


#  POSTER FUNCTION


def fetch_poster(movie_id):

    api_key = st.secrets["TMDB_API_KEY"]

    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US",
        timeout=10
    )

    data = response.json()

    poster_path = data.get('poster_path')

    if poster_path:
        return "https://image.tmdb.org/t/p/w500" + poster_path

    return "https://placehold.co/500x750?text=No+Poster"




# RECOMMENDATION FUNCTION

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for movie_item in movies_list:
        movie_id = movies.iloc[movie_item[0]].movie_id

        recommended_movies.append(
            movies.iloc[movie_item[0]].title
        )

        recommended_movies_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movies, recommended_movies_posters


#  LOAD DATA

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))

movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))


# WEBSITE HEADER

st.markdown(
    '<h1 class="main-title">CINE<span>MATCH</span> 🎬</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Discover your next favourite movie.</p>',
    unsafe_allow_html=True
)


#  HERO SECTION

st.markdown("""
<div class="hero">
    <h2>Find Movies You'll Love 🍿</h2>
    <p>
        Select a movie you enjoy, and our recommendation system
        will discover five movies with similar content.
    </p>
</div>
""", unsafe_allow_html=True)


#  MOVIE SELECTION

st.markdown(
    '<h3 style="color:white;">🎥 Choose Your Favourite Movie</h3>',
    unsafe_allow_html=True
)

selected_movie_name = st.selectbox(
    'Select a movie from the collection',
    movies['title'].values
)

st.write("")

recommend_button = st.button("✨  RECOMMEND MOVIES")




#  DISPLAY RECOMMENDATIONS

if recommend_button:

    # Get selected movie
    selected_movie = movies[
        movies['title'] == selected_movie_name
    ].iloc[0]

    selected_poster = fetch_poster(selected_movie.movie_id)

    # Featured Movie Section
    st.markdown("""
        <div class="recommend-heading">
            🎬 Your Selected Movie
        </div>
    """, unsafe_allow_html=True)

    poster_col, details_col = st.columns([1, 2])

    with poster_col:
        st.image(selected_poster, width=280)

    with details_col:
        st.markdown(
            '<div class="featured-title">YOUR PICK</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="featured-name">{selected_movie_name}</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
            <p class="featured-description">
                Great choice! Discover more movies selected
                especially for your viewing experience.
            </p>
        """, unsafe_allow_html=True)

        st.markdown(
            '<h4 style="color:#e50914;">'
            '🍿 Ready for your next movie?</h4>',
            unsafe_allow_html=True
        )

    # Get recommendations
    names, posters = recommend(selected_movie_name)

    # Recommendation Section
    st.markdown("""
        <div class="recommend-heading">
            🍿 Because You Watched This Movie
        </div>
    """, unsafe_allow_html=True)

    # Display five recommendations
    columns = st.columns(5, gap="medium")

    for index, col in enumerate(columns):

        if index < len(names):

            with col:

                st.image(
                    posters[index],
                    use_container_width=True
                )

                st.markdown(
                    f'<div class="movie-name">{names[index]}</div>',
                    unsafe_allow_html=True
                )
#  FOOTER

st.markdown("""
<div class="footer">
    <p>🎬 CineMatch | Movie Recommendation System</p>
    <p>Powered by Machine Learning & TMDB</p>
</div>
""", unsafe_allow_html=True)