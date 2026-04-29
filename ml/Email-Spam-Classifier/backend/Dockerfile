FROM python:3.11

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir -r /code/requirements.txt

ENV NLTK_DATA /nltk_data/ ADD . $NLTK_DATA

RUN python -m nltk.downloader stopwords -d /usr/share/nltk_data

RUN python -m nltk.downloader punkt -d /usr/share/nltk_data

COPY ./files /code/files

EXPOSE 8000

CMD ["uvicorn", "files.server:app", "--host", "0.0.0.0", "--port", "8080"]
