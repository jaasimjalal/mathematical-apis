# Mathematical APIs Service

A FastAPI-based microservice for performing various mathematical operations.

## Overview

This service provides RESTful APIs for mathematical calculations including arithmetic operations, trigonometric functions, statistics, and more.

## API Endpoints

### Basic Arithmetic
- `POST /api/v1/arithmetic/add` - Add two numbers
- `POST /api/v1/arithmetic/subtract` - Subtract two numbers
- `POST /api/v1/arithmetic/multiply` - Multiply two numbers
- `POST /api/v1/arithmetic/divide` - Divide two numbers

### Advanced Operations
- `POST /api/v1/advanced/power` - Calculate power
- `POST /api/v1/advanced/sqrt` - Calculate square root
- `POST /api/v1/advanced/log` - Calculate logarithm
- `POST /api/v1/advanced/factorial` - Calculate factorial

### Trigonometry
- `POST /api/v1/trigonometry/sin` - Sine function
- `POST /api/v1/trigonometry/cos` - Cosine function
- `POST /api/v1/trigonometry/tan` - Tangent function

### Statistics
- `POST /api/v1/statistics/mean` - Calculate mean
- `POST /api/v1/statistics/median` - Calculate median
- `POST /api/v1/statistics/standard-deviation` - Calculate standard deviation

### Health Check
- `GET /health` - Service health status

## Local Development

### Prerequisites
- Python 3.9+
- pip

### Installation
```bash
pip install -r requirements.txt
```

### Running the Service
```bash
uvicorn main:app --host 0.0.0.0 --port 3000 --reload
```

## Docker

### Build
```bash
docker build -t mathematical-apis .
```

### Run
```bash
docker run -p 3000:3000 mathematical-apis
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Service port | 3000 |
| `ENVIRONMENT` | Environment name | development |

## Example Requests

### Add two numbers
```bash
curl -X POST "http://localhost:3000/api/v1/arithmetic/add" \
  -H "Content-Type: application/json" \
  -d '{"a": 10, "b": 5}'
```

### Calculate power
```bash
curl -X POST "http://localhost:3000/api/v1/advanced/power" \
  -H "Content-Type: application/json" \
  -d '{"base": 2, "exponent": 3}'
```

### Calculate mean
```bash
curl -X POST "http://localhost:3000/api/v1/statistics/mean" \
  -H "Content-Type: application/json" \
  -d '{"numbers": [1, 2, 3, 4, 5]}'
```