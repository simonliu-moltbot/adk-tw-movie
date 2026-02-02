IMAGE_NAME=adk-tw-movie

.PHONY: build run dev test clean

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -p 8000:8000 --env-file .env $(IMAGE_NAME)

dev:
	adk web . --port 8000 --reload_agents

test:
	python3 -m tw_movie.main

clean:
	rm -rf .venv
	find . -type d -name "__pycache__" -exec rm -rf {} +
