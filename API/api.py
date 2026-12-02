import requests
from django.conf import settings

# Replace 'YOUR_API_KEY' with your TMDb API key
API_KEY = settings.TMDB_API_KEY

# Base URL for TMDb API
BASE_URL = 'https://api.themoviedb.org/3'

def discover_movies(page=1):
    endpoint = f'{BASE_URL}/discover/movie'

    params = {
        'api_key': API_KEY,
        'sort_by': 'popularity.desc',
        'release_date.gte': '2022-01-01',
        'page': page,
    }

    try:
        response = requests.get(endpoint, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("Check data")
        print(data)
        return data

    except requests.RequestException as e:
        print(f"TMDB API request failed: {e}")
        return {"results": []}

# if __name__ == '__main__':
#     discover_movies()

def search(name):
    base_url = 'https://api.themoviedb.org/3'

    search_endpoint = '/search/movie'

    # Construct the URL for the search request
    url = f'{base_url}{search_endpoint}?api_key={API_KEY}&query={name}'


    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    return data


def findMovie(id):
    url = f'https://api.themoviedb.org/3/movie/{id}?&append_to_response=videos,credits&api_key={API_KEY}'
    
    response = requests.get(url)
    movie_data = response.json()
    
    return movie_data