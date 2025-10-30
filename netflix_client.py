from typing import List, Optional
from step1 import Movie, Show

class NetflixClient:
    def __init__(self):
        # Създаваме примерни данни
        self.movies = [
            Movie(id="m1", title="Inception", rating=8.8),
            Movie(id="m2", title="Interstellar", rating=8.6),
        ]
        self.shows = [
            Show(id="s1", title="Stranger Things", seasons=4),
            Show(id="s2", title="Dark", seasons=3),
        ]

    def get_movie_by_id(self, movie_id: str) -> Optional[Movie]:
        for movie in self.movies:
            if movie.id == movie_id:
                return movie
            
        return None
    
    def get_show_by_id(self, show_id: str) -> Optional[Show]:
        for show in self.shows:
            if show.id == show_id:
                return show
            
        return None
    
    def search(self, title: str) -> List:
        """Търси филми и сериали по част от заглавие"""
        results = []
        for item in self.movies + self.shows:
            if title.lower() in item.title.lower():
                results.append(item)
        return results
    
if __name__ == "__main__":
    client = NetflixClient()

    # Търсим филм по ID
    movie = client.get_movie_by_id("m1")
    print("Movie:", movie.title if movie else "Not found")

    # Търсим сериал по ID
    show = client.get_show_by_id("s2")
    print("Show:", show.title if movie else "Not found")

    # Търсим по заглавие
    results = client.search("dark")
    print("Search results:")
    for item in results:
        print("-", item.title)
