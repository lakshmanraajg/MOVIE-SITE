import streamlit as st
import pandas as pd
import requests
import pickle
import sqlite3
from streamlit_option_menu import option_menu

# ✅ Set page config as the first Streamlit command
st.set_page_config(page_title="Movie Recommendation System", layout="wide")

# -------------------- DATABASE SETUP -------------------- #
conn = sqlite3.connect('recommendations.db', check_same_thread=False)
c = conn.cursor()

# Table for recommendation history
c.execute('''
    CREATE TABLE IF NOT EXISTS recommendations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_title TEXT NOT NULL,
        recommended_title TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')

# 🆕 Table for movie watch status
c.execute('''
    CREATE TABLE IF NOT EXISTS movie_status (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_title TEXT NOT NULL UNIQUE,
        status TEXT CHECK(status IN ('Already Watched', 'Want to Watch'))
    )
''')
conn.commit()

def log_recommendations(selected_movie, recommended_titles):
    for title in recommended_titles:
        c.execute(
            'INSERT INTO recommendations (movie_title, recommended_title) VALUES (?, ?)',
            (selected_movie, title)
        )
    conn.commit()

def get_recent_recommendations(limit=10):
    c.execute(
        '''SELECT movie_title, recommended_title, timestamp FROM recommendations
           ORDER BY timestamp DESC LIMIT ?''',
        (limit,)
    )
    return c.fetchall()

# 🆕 Save or update movie status
def save_movie_status(movie_title, status):
    c.execute('''
        INSERT INTO movie_status (movie_title, status)
        VALUES (?, ?)
        ON CONFLICT(movie_title) DO UPDATE SET status=excluded.status
    ''', (movie_title, status))
    conn.commit()

# 🆕 Retrieve movie status
def get_movie_status(movie_title):
    c.execute('SELECT status FROM movie_status WHERE movie_title = ?', (movie_title,))
    result = c.fetchone()
    return result[0] if result else None
# ---------------------------------------------------------- #

# Load the processed data and similarity matrix
with open('movie_data.pkl', 'rb') as file:
    movies, cosine_sim = pickle.load(file)

# TMDB API Key
api_key = '20acfc03e23f45a63246a3a3488d95a2'

def get_recommendations(title, cosine_sim=cosine_sim, n_recommendations=10):
    if title not in movies['title'].values:
        return pd.DataFrame()
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:n_recommendations + 1]
    movie_indices = [i[0] for i in sim_scores]
    cols = ['title', 'movie_id', 'genres', 'vote_average']
    cols = [col for col in cols if col in movies.columns]
    return movies.iloc[movie_indices][cols]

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
            if isinstance(genres, str):
                all_genres.update(genres.split('|'))
    selected_genres = st.multiselect("Filter by genres", sorted(list(all_genres)))

    # 🆕 Show recent recommendations
    st.write("---")
    st.subheader("🕓 Recent Recos")
    recent = get_recent_recommendations()
    for movie_title, recommended_title, ts in recent:
        st.markdown(f"**{movie_title}** → _{recommended_title}_  \n🕒 {ts}")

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

            if not recommendations.empty:
                log_recommendations(selected_movie, recommendations['title'].tolist())

            st.success(f"Found {len(recommendations)} recommendations!")

            cols = st.columns(5)
            for idx, (col, (_, movie)) in enumerate(zip(cols * ((len(recommendations) // 5) + 1), recommendations.iterrows())):
                with col:
                    movie_details = fetch_movie_details(movie['movie_id'])
                    trailer_url = fetch_movie_trailer(movie['movie_id'])

                    st.image(movie_details['poster_url'], width=130)
                    st.write(f"**{movie['title']}**")
                    vote_average = movie.get('vote_average', 'N/A')
                    st.write(f"⭐ {vote_average:.1f}" if vote_average != 'N/A' else "⭐ No Rating")
                    if trailer_url:
                        st.markdown(f"[▶ Watch Trailer]({trailer_url})", unsafe_allow_html=True)
                    with st.expander("More Info"):
                        st.write(f"**Release Date:** {movie_details['release_date']}")
                        st.write(f"**Runtime:** {movie_details['runtime']} minutes")
                        st.write(f"**Overview:** {movie_details['overview']}")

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

                        # 🆕 Movie status selector
                        current_status = get_movie_status(movie['title'])
                        new_status = st.selectbox(
                            "Your status for this movie:",
                            ["", "Already Watched", "Want to Watch"],
                            index=["", "Already Watched", "Want to Watch"].index(current_status) if current_status else 0,
                            key=f"status_{movie['title']}"
                        )

                        if new_status and new_status != current_status:
                            save_movie_status(movie['title'], new_status)
                            st.success(f"Status updated to '{new_status}'!")
        else:
            st.warning("No movies found matching your search.")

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
    - 🆕 Track recent recommendations using a database
    - 🆕 Mark movies as Already Watched or Want to Watch
    """)
