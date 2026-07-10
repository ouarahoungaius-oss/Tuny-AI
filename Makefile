.PHONY: help install dev test lint format clean run

help:
	@echo "Tuny-AI Development Commands"
	@echo ""
	@echo "install       Install dependencies"
	@echo "dev          Install dev dependencies"
	@echo "test         Run tests"
	@echo "lint         Run linters"
	@echo "format       Format code"
	@echo "clean        Clean cache and build files"
	@echo "run          Run API server"

install:
	pip install -r requirements.txt

dev: install
	pip install -r requirements-dev.txt

test:
	pytest

lint:
	flake8 src/ tests/
	black --check src/ tests/

format:
	black src/ tests/

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache/ .coverage htmlcov/ dist/ build/ *.egg-info/

run:
	uvicorn src.api.main:app --reload
