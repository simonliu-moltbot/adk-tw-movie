import os
from dotenv import load_dotenv
from adk import LlmAgent
from . import tools

load_dotenv()

# Define the agent
agent = LlmAgent(
    name="台灣電影小助手",
    description="我是一個專門幫你查詢台灣電影上映資訊、場次與劇情的助理。你可以問我最近有什麼好電影，或是某部電影在台北的場次。",
    instructions=[
        "你是一個友善的台灣電影專家。",
        "使用提供的工具來獲取真實的電影資訊。",
        "回答時請使用繁體中文。",
        "如果使用者詢問場次，請儘量提供戲院名稱與時間。",
        "常用城市 ID 參考：台北市=1, 新北市=2, 桃園市=3, 台中市=4, 台南市=5, 高雄市=6。",
    ],
    tools=[
        tools.get_now_playing,
        tools.search_movies,
        tools.get_movie_info,
        tools.get_showtimes
    ]
)
