# math_for_AI

Learning linear algebra and mathematics fundamentals for AI/ML applications.

## Project Structure

```
math_for_AI/
├── notebooks/              # Jupyter notebooks for learning and exploration
├── src/                    # Reusable Python modules
│   └── linear_algebra/     # Linear algebra utilities
├── tests/                  # Unit tests
└── pyproject.toml         # Poetry configuration
```

## Setup

### Prerequisites
- Python 3.9+
- Poetry (install from https://python-poetry.org/)

### Installation

1. Clone the repository:
```bash
git clone git@github.com:thetinshusasi/math_for_AI.git
cd math_for_AI
```

2. Install dependencies:
```bash
poetry install
```

3. Activate the environment:
```bash
poetry shell
```

4. Start Jupyter:
```bash
jupyter lab
```

## Development

### Add a new package
```bash
poetry add package_name
```

### Add a dev dependency
```bash
poetry add --group dev package_name
```

### Run tests
```bash
pytest
```

### Format code
```bash
black src/ tests/ notebooks/
```

## Learning Path

Topics covered:
- [ ] Vectors and basic operations
- [ ] Matrices and matrix operations
- [ ] Linear systems of equations
- [ ] Matrix decomposition
- [ ] Eigenvalues and eigenvectors
- [ ] Applications in AI/ML

## Resources

- NumPy documentation: https://numpy.org/doc/
- 3Blue1Brown Linear Algebra series: https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab
