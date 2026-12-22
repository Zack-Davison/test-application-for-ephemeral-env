FROM python:3.15.3-slim

WORKDIR /app

COPY . /app

RUN pip install . && rm -rf build *.egg-info

EXPOSE 8000
CMD ["fastapi", "run", "src/main.py", "--port", "8000"]