import asyncio
from tw_movie.agent import agent

async def main():
    print("Welcome to Taiwan Movie Agent!")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            break
            
        response = await agent.run(user_input)
        print(f"Agent: {response.text}")

if __name__ == "__main__":
    asyncio.run(main())
