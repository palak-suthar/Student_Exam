FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main_student:app", "--host", "0.0.0.0", "--port", "8000"]


# Build Docker image: 
# docker build -t fastapi-app .

# Run Docker container:
# docker run -d -p 8000:8000 fastapi-app



# docker logs student-container
# docker stop student-container
# docker start student-container
# docker rm -f student-container
# docker images

# remove image :
    # docker rmi student-api