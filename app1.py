import streamlit as st
import pandas as pd
import requests
import pickle
from streamlit_option_menu import option_menu

# ✅ Set page config as the first Streamlit command
st.set_page_config(page_title="Movie Recommendation System", layout="wide")

# Load the processed data and similarity matrix
with open('movie_data.pkl', 'rb') as file:
    movies, cosine_sim = pickle.load(file)

# TMDB API Key
api_key = '20acfc03e23f45a63246a3a3488d95a2'  # Replace with your TMDB API key

# Function to get movie recommendations
def get_recommendations(title, cosine_sim=cosine_sim, n_recommendations=10):
    if title not in movies['title'].values:
        return pd.DataFrame()  # Return an empty dataframe if the title is not in the movies list
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:n_recommendations + 1]
    movie_indices = [i[0] for i in sim_scores]
    # Ensure required columns exist
    cols = ['title', 'movie_id', 'genres', 'vote_average']
    cols = [col for col in cols if col in movies.columns]
    return movies.iloc[movie_indices][cols]

# Fetch movie poster and details from TMDB API
def fetch_movie_details(movie_id):
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}'
    response = requests.get(url)
    data = response.json()
    poster_path = data.get('poster_path', '')
    full_path = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else ""
    return {
        'poster_url': full_path,
        'overview': data.get('overview', 'No overview available'),
        'release_date': data.get('release_date', 'N/A'),
        'runtime': data.get('runtime', 'N/A'),
        'vote_average': data.get('vote_average', 'N/A')
    }

# Fetch trailer link from TMDB
def fetch_movie_trailer(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key={api_key}"
    response = requests.get(url)
    data = response.json()
    for video in data.get('results', []):
        if video.get('site') == 'YouTube' and video.get('type') == 'Trailer':
            return f"https://www.youtube.com/watch?v={video['key']}"
    return None

# Sidebar
with st.sidebar:
    st.title("Movie Recommendation System")
    st.write("---")

    selected = option_menu(
        menu_title=None,
        options=["Recommendations", "Search Movies", "About"],
        icons=["film", "search", "info-circle"],
        default_index=0,
    )

    st.write("---")
    st.write("Settings")
    n_recommendations = st.slider("Number of recommendations", 5, 20, 10)

    all_genres = set()
    if 'genres' in movies.columns:
        for genres in movies['genres']:
            # Make sure genres are split correctly if they're stored as strings separated by '|'
            if isinstance(genres, str):
                all_genres.update(genres.split('|'))
    selected_genres = st.multiselect("Filter by genres", sorted(list(all_genres)))

# Recommendations Page
if selected == "Recommendations":
    st.title("🎬 Movie Recommendations")

    selected_movie = st.selectbox(
        "Search for a movie:",
        movies['title'].values,
        index=0,
        help="Type to search for a movie"
    )

    if st.button('Get Recommendations', type="primary"):
        with st.spinner('Finding similar movies...'):
            recommendations = get_recommendations(selected_movie, n_recommendations=n_recommendations)

            if selected_genres and 'genres' in recommendations.columns:
                recommendations = recommendations[
                    recommendations['genres'].apply(
                        lambda x: any(genre in x for genre in selected_genres)
                    )
                ]

            st.success(f"Found {len(recommendations)} recommendations!")

            cols = st.columns(5)
            for idx, (col, (_, movie)) in enumerate(zip(cols * ((len(recommendations) // 5) + 1), recommendations.iterrows())):
                with col:
                    movie_details = fetch_movie_details(movie['movie_id'])
                    trailer_url = fetch_movie_trailer(movie['movie_id'])

                    st.image(movie_details['poster_url'], width=130)
                    st.write(f"**{movie['title']}**")
                    # Check if vote_average exists and is a valid value before displaying
                    vote_average = movie.get('vote_average', 'N/A')
                    if vote_average != 'N/A':
                        st.write(f"⭐ {vote_average:.1f}")
                    else:
                        st.write("⭐ No Rating")
                    if trailer_url:
                        st.markdown(f"[▶ Watch Trailer]({trailer_url})", unsafe_allow_html=True)
                    with st.expander("More Info"):
                        st.write(f"**Release Date:** {movie_details['release_date']}")
                        st.write(f"**Runtime:** {movie_details['runtime']} minutes")
                        st.write(f"**Overview:** {movie_details['overview']}")

# Search Page
elif selected == "Search Movies":
    st.title("🔍 Search Movies")
    search_query = st.text_input("Enter movie title:", "")

    if search_query:
        search_results = movies[movies['title'].str.contains(search_query, case=False)]
        if not search_results.empty:
            for _, movie in search_results.iterrows():
                with st.expander(f"{movie['title']} (⭐ {movie.get('vote_average', 'N/A')})"):
                    movie_details = fetch_movie_details(movie['movie_id'])
                    trailer_url = fetch_movie_trailer(movie['movie_id'])
                    col1, col2 = st.columns([1, 2])
                    with col1:
                        st.image(movie_details['poster_url'], width=200)
                    with col2:
                        st.write(f"**Release Date:** {movie_details['release_date']}")
                        st.write(f"**Runtime:** {movie_details['runtime']} minutes")
                        st.write(f"**Overview:** {movie_details['overview']}")
                        if trailer_url:
                            st.markdown(f"[▶ Watch Trailer]({trailer_url})", unsafe_allow_html=True)
        else:
            st.warning("No movies found matching your search.")

# About Page
else:
    st.title("ℹ️ About")
    st.write("""
    ### Movie Recommendation System

    This application uses content-based filtering to recommend movies similar to your selected movie.
    It analyzes movie features like genres, keywords, and other metadata to find the most similar movies.

    **Features:**
    - Search and discover movies
    - Get personalized recommendations
    - Filter by genres
    - View detailed movie information
    - Watch trailers
    - Adjust number of recommendations

    The system uses the TMDB 5000 dataset and the TMDB API for movie information and posters.
    """)




