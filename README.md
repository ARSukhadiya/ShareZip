# ShareZip | Cross-Platform Data Sharing Service

This project is a simple cross-platform data sharing service built with Python and FastAPI.

## Objective

To create a service for sharing and storing data efficiently across different platforms. This implementation uses data compression to reduce the size of the stored data.

## Features

- **FastAPI Backend**: A modern, fast (high-performance) web framework for building APIs.
- **Data Compression**: Uses `zlib` to compress data before storing it, achieving significant reductions in data size.
- **SQLite Database**: A lightweight, file-based database for easy setup and portability. The application is designed to be easily adaptable to other SQL databases like MySQL or PostgreSQL.

## Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

1. **Clone the repository (or download the source code).**

2. **Install the dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

### Running the Service

To run the service, execute the following command in the root directory of the project:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### API Endpoints

- `POST /data`: Upload a file. The request should be a multipart/form-data with a `name` (string) and a `file` (the file to upload).
- `GET /data/{item_id}`: Retrieve a specific data item by its ID.
- `GET /data`: Get a list of all data items.

### Running Tests

To run the tests, you can use pytest:

```bash
pytest
```
