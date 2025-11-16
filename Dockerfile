FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

# Install dependencies with timeout and no-cache
RUN pip install --upgrade pip --default-timeout=100 --no-cache-dir
RUN pip install -r requirements.txt --default-timeout=100 --no-cache-dir

COPY . .

EXPOSE 8000 8501

CMD ["sh", "-c", "uvicorn app:app --host 0.0.0.0 --port 8000 & streamlit run streamlit_app.py --server.port 8501 --server.address 0.0.0.0"]
