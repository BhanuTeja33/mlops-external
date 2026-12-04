FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements-serving.txt .
RUN pip install --no-cache-dir -r requirements-serving.txt

COPY . .

# Ensure model is trained if not already present
RUN python -c "from pathlib import Path; import subprocess, sys; Path('models/best_model.joblib').exists() or subprocess.check_call([sys.executable, 'run_pipeline.py'])"

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
