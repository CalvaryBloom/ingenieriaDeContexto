# Gestor de Proyectos y Tareas con Django y Docker

> 🇬🇧 **English summary**  
> This project is a Dockerized Django backend for managing users, projects, and tasks.  
> It uses a custom user model, a clear separation into `users`, `projects`, and `tasks` apps, and a fully configured Django admin to manage all data.  
> The whole environment runs inside Docker, so anyone can spin it up with a single `docker-compose up --build -d` and start exploring the models, relationships, and admin interface.

Backend de ejemplo para la gestión de **usuarios**, **proyectos** y **tareas**, construido con **Django 4** y ejecutado en un entorno aislado con **Docker**.  
Incluye un panel de administración completo para crear, asignar y gestionar tareas, con **borrado en cascada** entre proyectos y tareas.

---

## 🎯 Objetivo del proyecto

- Practicar **ingeniería de contexto** y desarrollo guiado por un plan (`PLANNING.md`).
- Montar un backend completo con:
  - Modelo de usuario personalizado (`CustomUser`).
  - Apps separadas: `users`, `projects`, `tasks`.
  - Entorno reproducible vía Docker y `docker-compose`.
  - Panel de administración de Django configurado para gestionar todos los datos.

---

## 🧱 Tecnologías y stack

- **Lenguaje**: Python 3.12
- **Framework**: Django 4.2
- **Base de datos**: SQLite (por defecto de Django)
- **Contenedores**: Docker + Docker Compose
- **Servidor de desarrollo**: `python manage.py runserver 0.0.0.0:8000`

---

## 🏗 Arquitectura del proyecto

Estructura principal del backend:

```text
.
├── config/           # Proyecto principal de Django (settings, urls, wsgi, asgi)
├── users/            # App de usuarios con modelo CustomUser
├── projects/         # App de proyectos
├── tasks/            # App de tareas
├── backend_docker/   # Directorio raíz creado según el plan (placeholder)
├── manage.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── PLANNING.md       # Documento de planificación fase a fase
```

### Apps

- **users**
  - `CustomUser` que hereda de `AbstractUser`.
  - Configurado globalmente en `settings.py`:
    ```python
    AUTH_USER_MODEL = 'users.CustomUser'
    ```

- **projects**
  - Modelo `Project`:
    - Campos: `name`, `description`, `owner`, `created_at`, `updated_at`.
    - `owner`: `ForeignKey` al usuario personalizado (`CustomUser`) con `on_delete=models.CASCADE`.

- **tasks**
  - Modelo `Task`:
    - Campos: `title`, `description`, `completed`, `project`, `assigned_to`,
      `created_at`, `due_date`, `updated_at`.
    - `project`: `ForeignKey` a `Project` (`on_delete=models.CASCADE`).
    - `assigned_to`: `ForeignKey` a `CustomUser` (`on_delete=models.CASCADE`).
  - Esto garantiza **borrado en cascada**:
    - Si se borra un proyecto, desaparecen sus tareas asociadas.
    - Si se borra un usuario, se eliminan sus proyectos y tareas asignadas.

---

## 🐳 Entorno Docker

### Dockerfile

- Basado en `python:3.12-slim`.
- Instala dependencias de `requirements.txt`.
- Establece `WORKDIR /app`.
- Expone el puerto `8000`.

### docker-compose.yml

- Servicio `web`:
  - Construido a partir del `Dockerfile`.
  - Puerto mapeado: `8000:8000`.
  - Volumen: `.:/app` para sincronizar el código local con el contenedor.
  - Comando: `python manage.py runserver 0.0.0.0:8000`.

---

## 🚀 Puesta en marcha

Requisitos previos:

- Docker Desktop instalado y en ejecución.

Pasos:

```bash
# 1. Construir la imagen y levantar el contenedor
docker-compose up --build -d

# 2. (Opcional) Ver estado de los servicios
docker-compose ps
```

La aplicación quedará disponible en:

- `http://localhost:8000` – página de inicio por defecto de Django.
- `http://localhost:8000/admin` – panel de administración.

---

## 🔐 Usuario administrador

Durante la fase de migraciones se creó un **superusuario** por defecto:

- **Usuario**: `Borja`
- **Email**: `borja@example.com`
- **Contraseña**: `admin123`

Puedes iniciar sesión en `http://localhost:8000/admin` con esas credenciales y cambiarlas después desde el propio panel.

---

## 🧭 Panel de administración (CRUD)

Se configuró el admin de Django para trabajar cómodamente con los modelos:

### Users (`users/admin.py`)

- Registro de `CustomUser` usando la clase `UserAdmin` de Django:
  - Soporta búsqueda, filtros y formularios estándar de usuarios.

### Projects (`projects/admin.py`)

- `ProjectAdmin` con:
  - `list_display`: `name`, `owner`, `created_at`, `updated_at`.
  - `list_filter`: `created_at`.
  - `search_fields`: `name`, `description`.
  - `readonly_fields`: `created_at`, `updated_at`.

### Tasks (`tasks/admin.py`)

- `TaskAdmin` con:
  - `list_display`: `title`, `project`, `assigned_to`, `completed`,
    `created_at`, `due_date`, `updated_at`.
  - `list_filter`: `completed`, `assigned_to`, `due_date`.
  - `search_fields`: `title`, `description`.
  - `ordering`: `-created_at`.
  - `readonly_fields`: `created_at`, `updated_at`.

---

## ✅ Pruebas funcionales clave

Para validar el comportamiento se siguieron estos pasos:

1. **Acceso al panel**  
   - Verificado que `http://localhost:8000/admin` responde correctamente (redirección a login cuando no hay sesión).

2. **Login**  
   - Inicio de sesión previsto con `Borja` / `admin123`.

3. **Prueba de relaciones y cascada** (realizada desde el shell de Django):
   - Creación de un `Project` asociado al usuario Borja.
   - Creación de una `Task` asociada a ese proyecto y a Borja.
   - Borrado del proyecto y comprobación de que la tarea desaparece automáticamente
     (borrado en cascada funcionando correctamente).

---

## 🧩 Resumen de diseño

- **Alta cohesión y bajo acoplamiento**:
  - Apps separadas por dominio (`users`, `projects`, `tasks`).
- **Modelo de usuario extendible**:
  - CustomUser basado en `AbstractUser` listo para crecer.
- **Entorno reproducible**:
  - Cualquiera puede levantar el backend con un solo comando de Docker.
- **Pruebas guiadas por plan**:
  - Todo el desarrollo se ha seguido y marcado paso a paso en `PLANNING.md`,
    asegurando una ejecución ordenada por fases.

---

## 📌 Posibles mejoras futuras

- Añadir una API REST (por ejemplo, con **Django REST Framework**).
- Implementar autenticación basada en tokens/JWT.
- Añadir tests automatizados (unitarios e integrados).
- Internacionalización de la interfaz de administración y mensajes.
- Despliegue a un entorno en la nube (Heroku, Railway, Render, etc.) usando la misma configuración Docker.

---

## 🧑‍💻 Autor

Proyecto desarrollado por **Borja**, utilizando un enfoque guiado por fases e ingeniería de contexto para documentar y hacer transparente todo el proceso de construcción del backend.

