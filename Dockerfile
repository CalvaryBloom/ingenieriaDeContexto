# Imagen oficial de Python
FROM python:3.12-slim

# Directorio de trabajo en el contenedor
WORKDIR /app

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código (se sincroniza también por volumen en desarrollo)
COPY . .

# Puerto por defecto de Django
EXPOSE 8000

# Comando por defecto: servidor de desarrollo
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
