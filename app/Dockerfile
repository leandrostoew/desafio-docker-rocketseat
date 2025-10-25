FROM python:3.12-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY --from=build /root/.local /root/.local
ENV PATH="/root/.local/bin:${PATH}"
COPY main.py .
EXPOSE 8080
# Healthcheck sem curl (usa Python stdlib)
HEALTHCHECK --interval=15s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request as u; u.urlopen('http://localhost:8080/health')" || exit 1
CMD ["python","main.py"]

