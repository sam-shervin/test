FROM python:3.12-alpine
COPY server.py /srv/server.py
USER nobody
EXPOSE 8000
CMD ["python", "-u", "/srv/server.py"]
