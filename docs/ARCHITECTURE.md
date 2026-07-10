"""Documentation for project architecture"""
# Architecture Documentation

## Project Structure

```
Tuny-AI/
├── src/
│   ├── __init__.py
│   ├── config.py              # Configuration management
│   ├── core/                  # Core functionality
│   │   ├── __init__.py
│   │   ├── data.py            # Data processing
│   │   └── utils.py           # Utility functions
│   ├── models/                # ML/AI Models
│   │   ├── __init__.py
│   │   ├── base.py            # Base model class
│   │   └── classifiers.py     # Classification models
│   └── api/                   # REST API
│       ├── __init__.py
│       ├── main.py            # FastAPI application
│       └── routes.py          # API routes
├── tests/
│   ├── __init__.py
│   ├── test_core.py
│   ├── test_models.py
│   └── test_api.py
├── docs/
│   ├── ARCHITECTURE.md        # This file
│   ├── API.md                 # API documentation
│   └── GUIDES.md              # Usage guides
├── scripts/
│   ├── train.py               # Model training script
│   ├── evaluate.py            # Model evaluation
│   └── seed_data.py           # Seed database
├── README.md
├── CONTRIBUTING.md
├── requirements.txt
├── pyproject.toml
├── Makefile
└── .gitignore
```

## Module Descriptions

### Core Module (`src/core/`)
- **data.py**: Data loading, preprocessing, and splitting
- **utils.py**: General utilities (logging, validation, etc.)

### Models Module (`src/models/`)
- **base.py**: Abstract base class for all models
- **classifiers.py**: Classification model implementations

### API Module (`src/api/`)
- **main.py**: FastAPI application with endpoints
- **routes.py**: Route definitions for versioned API

### Configuration (`src/config.py`)
- Environment-specific configuration
- Settings management

## Data Flow

1. Data is loaded via `core.data.load_data()`
2. Preprocessing via `core.data.preprocess_data()`
3. Data split into train/test sets
4. Models trained using `models.classifiers`
5. Predictions exposed via API endpoints

## Running the Application

```bash
make run          # Start API server
make test         # Run tests
make train        # Train models
```
