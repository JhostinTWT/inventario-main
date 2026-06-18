FROM python:3.11-slim

# Crear directorio de la app
WORKDIR /app

# Copiar archivos del backend
COPY ./backend /app

# Actualizar pip e instalar dependencias
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Variables por defecto
ENV HOST=0.0.0.0
ENV PORT=8000

# Exponer puerto (documental)
EXPOSE 8000

# Ejecutar Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
