from dataclasses import dataclass
from typing import Optional, List
@dataclass
class Movie:
    id: str
    title: str
    overview: Optional[str] = None
    release_date: Optional[str] = None
    genres: Optional[List[str]] = None
    rating: Optional[float] = None
    runtime: Optional[int] = None
    
@dataclass
class Show:
    id: str
    title: str
    overview: Optional[str] = None
    release_date: Optional[str] = None
    genres: Optional[List[str]] = None
    rating: Optional[float] = None
    seasons: Optional[int] = None

@dataclass
class User:
    id: str
    name: str
    watchlist: List = None
    def __post_init__(self):
        # Ако watchlist не е подаден, създаваме даден списък
        if self.watchlist is None:
            self.watchlist = []

    def add_to_watchlist(self, media):
        if media not in self.watchlist:
            self.watchlist.append(media)

    def remove_from_watchlist(self, media_id: str):
        self.watchlist = [m for m in self.watchlist if m.id != media_id]

if __name__ == "__main__":
    # Създаваме филм
    m = Movie(id="m1", title="Inception", rating=8.8)
    # Създаваме сериал
    s = Show(id="s1", title="Stranger Things", seasons= 4)
    # Създаваме потребител
    u = User(id="u1", name="Ivan")

    # Добавяме филма и сериала в списъка за гледане
    u.add_to_watchlist(m)
    u.add_to_watchlist(s)

    # Отпечатваме watchlist-а
    # Отпечатваме watchlist-а
    print("Watchlist на", u.name, ":")
    for item in u.watchlist:
        print("-", item.title)
