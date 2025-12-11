FROM python:3.11-slim

ENV APP_HOME=/opt/simpletimeservice
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

WORKDIR $APP_HOME

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN chown -R appuser:appgroup $APP_HOME

USER appuser

EXPOSE 8080
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app", "--workers", "2", "--timeout", "30"]
