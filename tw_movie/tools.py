import httpx
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import re

BASE_URL = "https://movies.yahoo.com.tw"

def get_now_playing() -> List[Dict]:
    """
    獲取目前正在上映的電影列表。
    Returns a list of dictionaries containing movie titles and their IDs.
    """
    url = f"{BASE_URL}/movie_intheaters.html"
    response = httpx.get(url, follow_redirects=True)
    soup = BeautifulSoup(response.text, "html.parser")
    
    movies = []
    items = soup.select(".release_info_text")
    for item in items:
        title_tag = item.select_one(".release_movie_name a")
        if title_tag:
            title = title_tag.text.strip()
            link = title_tag["href"]
            # Extract movie ID from link like https://movies.yahoo.com.tw/movieinfo_main/xxx-12345
            movie_id = link.split("/")[-1]
            movies.append({"title": title, "id": movie_id, "url": link})
    
    return movies[:15]  # Return top 15 for brevity

def search_movies(query: str) -> List[Dict]:
    """
    搜尋電影。
    Search for movies by name.
    """
    url = f"{BASE_URL}/moviesearch_result.html"
    params = {"keyword": query}
    response = httpx.get(url, params=params, follow_redirects=True)
    soup = BeautifulSoup(response.text, "html.parser")
    
    movies = []
    items = soup.select(".release_info_text")
    for item in items:
        title_tag = item.select_one(".release_movie_name a")
        if title_tag:
            title = title_tag.text.strip()
            link = title_tag["href"]
            movie_id = link.split("/")[-1]
            movies.append({"title": title, "id": movie_id, "url": link})
    
    return movies

def get_movie_info(movie_id: str) -> Dict:
    """
    獲取特定電影的詳細資訊（如劇情大綱、預告片連結、評分）。
    Get detailed info for a specific movie ID.
    """
    url = f"{BASE_URL}/movieinfo_main/{movie_id}"
    response = httpx.get(url, follow_redirects=True)
    soup = BeautifulSoup(response.text, "html.parser")
    
    info = {}
    title = soup.select_one(".movie_intro_info_r h1")
    if title:
        info["title"] = title.text.strip()
    
    rating = soup.select_one(".score_num")
    if rating:
        info["rating"] = rating.text.strip()
        
    intro = soup.select_one("#story")
    if intro:
        info["description"] = intro.text.strip()
        
    return info

def get_showtimes(movie_id: str, city_id: Optional[int] = None) -> List[Dict]:
    """
    獲取特定電影在各戲院的場次。可以選擇城市 ID。
    Get showtimes for a movie. city_id is optional (e.g., Taipei=1).
    """
    # Yahoo movies uses a specific format for showtimes
    # Typically: https://movies.yahoo.com.tw/movietime_result.html/id=XXXX
    movie_numeric_id = movie_id.split("-")[-1]
    url = f"{BASE_URL}/movietime_result.html/id={movie_numeric_id}"
    if city_id:
        url += f"&area_id={city_id}"
        
    response = httpx.get(url, follow_redirects=True)
    soup = BeautifulSoup(response.text, "html.parser")
    
    results = []
    areas = soup.select(".area_timebox")
    for area in areas:
        area_name = area.select_one(".area_title").text.strip()
        theaters = area.select(".theater_content")
        for theater in theaters:
            theater_name = theater.select_one(".theater_top a").text.strip()
            times = [t.text.strip() for t in theater.select(".tmt")]
            results.append({
                "area": area_name,
                "theater": theater_name,
                "times": times
            })
            
    return results
