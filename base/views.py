from django.shortcuts import render
from API import api
# Create your views here.


def index(request):
    data = api.discover_movies()

    results = data.get("results", []) if isinstance(data, dict) else []

    context = {
        "img": results[0].get("backdrop_path") if results else None
    }

    return render(request, "index.html", context)

def get_all(request):
    try:
        page = int(request.GET.get("page", 1))
    except ValueError:
        page = 1
    page = min(max(page, 1), 500)

    data = api.discover_movies(page=page)
    if not isinstance(data, dict):
        data = {}

    total_pages = data.get("total_pages", page)
    if not isinstance(total_pages, int):
        total_pages = page
    total_pages = min(max(total_pages, 1), 500)

    current_page = min(page, total_pages)
    if current_page != page:
        data = api.discover_movies(page=current_page)
        if not isinstance(data, dict):
            data = {}

    results = data.get("results", []) if isinstance(data, dict) else []
    image_result = results[9] if len(results) > 9 else (results[0] if results else {})
    context = {
        "img": image_result.get("backdrop_path"),
        "results": results,
        "current_page": current_page,
        "total_pages": total_pages,
        "has_previous": current_page > 1,
        "has_next": current_page < total_pages,
        "previous_page": current_page - 1,
        "next_page": current_page + 1,
    }
    return render(request, "BrowseMovies.html", context)

def review(request):
     return render(request, "Review.html")

def favorites(request):
    return render(request, "Favorites.html")


def search_movie(request):
    movie_name = request.POST.get('movie_name', '') 

    data = api.search(movie_name)
    results = data.get("results", []) if isinstance(data, dict) else []
    context = {
        "img": results[0].get("backdrop_path") if results else None,
        "results": results,
        "movie_name": movie_name,
        "not_found": not results,
    }
    return render(request, "Movies.html", context)

def movie_item(request, id, link=""):
    print(id)
    movieItem = api.findMovie(id)
    videos = movieItem.get('videos', {}).get('results', [])
    trailers = []

    # if request.method == "POST":
    print(videos)
    for i in videos:
        # print(i['type'])
        if i.get('type') == 'Trailer' or i.get('type') == 'Teaser':
            trailers.append(i)
    trailer = videos[0].get('key') if videos else None
    if len(link) > 0:
        trailer = link
    context = {"movie_item": movieItem, "trailers": trailers[:5], "defaultTrailer": trailer}
    return render(request, "MovieItem.html", context)