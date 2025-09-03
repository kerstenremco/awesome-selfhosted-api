# Awesome-Selfhosted API

A self-hosted API to query [Awesome-Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) 🚀

This project clones the [awesome-selfhosted-data](https://github.com/awesome-selfhosted/awesome-selfhosted-data) repository and converts the YAML files into a SQLite database.  
The database is served via [FastAPI](https://fastapi.tiangolo.com/), making the Awesome-Selfhosted projects easily queryable.

---

## ⚡ Installation

### Using Docker

1. Clone this repository
2. Build the Docker image:
   ```bash
   docker build -t awesome-selfhosted-api .
   ```
3. Run the container:
   ```bash
   docker run -p 8000:8000 awesome-selfhosted-api
   ```

### Manual Setup

1. Clone this repository
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start FastAPI with Uvicorn:
   ```
   uvicorn app:app --host 0.0.0.0 --port 8000
   ```

## 📖 Usage

API documentation is available at /docs

The first time you run the API, the SQLite database needs to be built.
Simply open the /build endpoint.

## 🤝 Contributing

Pull requests are welcome!

## 📜 License & Attribution

This project uses data from Awesome-Selfhosted, licensed under CC BY-SA 3.0.

You must provide proper attribution when using this API or its data, and share any modifications under the same license.
