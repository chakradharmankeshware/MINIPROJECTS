import json
from urllib.parse import urlencode
from urllib.request import urlopen


def fetch_movie_info(movie_name):

    url = "http://www.omdbapi.com/"

    params = urlencode({
        "apikey": "9d63bbaa",
        "t": movie_name
    })

    with urlopen(f"{url}?{params}") as response:
        data = json.load(response)

    if data["Response"] == "True":

        movie_data = data

        title = movie_data["Title"]
        year = movie_data["Year"]
        genre = movie_data["Genre"]
        director = movie_data["Director"]
        rating = movie_data["imdbRating"]

        return title, year, genre, director, rating

    else:
        raise Exception("Failed to fetch movie data")


def main():

    try:
        movie_name = input("Enter movie name: ")

        title, year, genre, director, rating = fetch_movie_info(movie_name)

        print(f"Movie Name: {title}")
        print(f"Year: {year}")
        print(f"Genre: {genre}")
        print(f"Director: {director}")
        print(f"IMDb Rating: {rating}")

    except Exception as e:
        print(str(e))


if __name__ == "__main__":
    main()