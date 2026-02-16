Plan de Desarrollo: Backend Django en Docker (Gestor de Proyectos y Tareas)
Fase 1: Configuración de la Infraestructura Docker
Objetivo: Preparar el entorno aislado donde vivirá la aplicación antes de ejecutar cualquier comando de Python o Django.

[x] Crear el directorio principal del proyecto (ej. backend_docker).

[x] Crear el archivo requirements.txt indicando la dependencia de Django.

[x] Diseñar el archivo Dockerfile basado en una imagen oficial de Python, estableciendo el directorio de trabajo, copiando los requerimientos e instalándolos.

[x] Diseñar el archivo docker-compose.yml definiendo el servicio web (construido desde el Dockerfile), mapeando los puertos (ej. 8000:8000) y configurando un volumen para sincronizar el código local con el contenedor.

[x] Construir la imagen y levantar el contenedor en segundo plano (usando docker-compose up --build -d).

Fase 2: Inicialización del Proyecto Django
Objetivo: Generar la estructura base del framework ejecutando comandos dentro del contenedor ya activo.

[x] Ejecutar el comando django-admin startproject apuntando al directorio actual dentro del contenedor para crear el proyecto base (ej. core o config).

[x] Ajustar settings.py para permitir la ejecución en el host de Docker (ej. añadir * o localhost a ALLOWED_HOSTS).

Fase 3: Creación de las Aplicaciones (Apps)
Objetivo: Generar las aplicaciones de forma modular para garantizar una alta cohesión y bajo acoplamiento, tal como se recomienda en el diseño de software.

[x] Ejecutar el comando startapp dentro del contenedor para crear la app users.

[x] Ejecutar el comando startapp dentro del contenedor para crear la app projects.

[x] Ejecutar el comando startapp dentro del contenedor para crear la app tasks.

[x] Registrar las tres aplicaciones en la lista INSTALLED_APPS dentro de settings.py, respetando el orden de dependencia (users, projects, tasks).

Fase 4: Modelado de Datos y Relaciones
Objetivo: Definir las entidades de la base de datos sin generar migraciones todavía, respetando la jerarquía de dependencias.

[x] App Users: Crear un modelo de usuario personalizado (CustomUser) heredando de las clases base de Django.

[x] Configuración global: Indicar a Django que utilice este nuevo modelo en settings.py mediante la variable AUTH_USER_MODEL.

[x] App Projects: Crear el modelo Project. Definir sus campos de texto y establecer una relación de clave foránea (Foreign Key) hacia el modelo de usuario personalizado (representando al dueño o creador del proyecto) con borrado en cascada.

[x] App Tasks: Crear el modelo Task. Definir campos como título, descripción, booleanos (completada) y fechas (creación, límite).

[x] Relaciones de Tasks: Añadir a Task una clave foránea hacia Project y otra hacia el modelo de usuario (para saber quién tiene asignada la tarea), ambas con políticas de borrado en cascada.

Fase 5: Migraciones y Persistencia
Objetivo: Traducir los modelos de Python a tablas en la base de datos (SQLite por defecto) e inicializar el administrador.

[x] Ejecutar el comando makemigrations dentro del contenedor, priorizando la app users para consolidar el modelo de autenticación.

[x] Ejecutar el comando makemigrations genérico para el resto de aplicaciones (projects, tasks).

[x] Ejecutar el comando migrate dentro del contenedor para aplicar los cambios a la base de datos.

[x] Ejecutar el comando createsuperuser de forma interactiva en el contenedor para configurar el acceso al panel de administración.

Fase 6: Configuración del Panel de Administración (CRUD web)
Objetivo: Habilitar y personalizar la interfaz visual de Django para gestionar fácilmente los registros.

[x] App Users: Registrar CustomUser en admin.py utilizando la clase de administración de usuarios de Django.

[x] App Projects: Registrar el modelo Project en su respectivo admin.py, configurando qué columnas se muestran en el listado principal (list_display).

[x] App Tasks: Registrar el modelo Task en su admin.py.

[x] Filtros de Tasks: Configurar list_display (mostrar título, proyecto, usuario, estado, fechas), list_filter (filtrar por estado completado, usuario y fecha límite) y opciones de ordenación.

Fase 7: Pruebas de Funcionamiento
Objetivo: Validar que toda la estructura funciona correctamente de forma integral.

[x] Acceder al panel de administración desde el navegador (http://localhost:8000/admin).

[x] Iniciar sesión con el superusuario creado.

[x] Crear un proyecto de prueba asignado al usuario.

[x] Crear una tarea de prueba asociada a ese proyecto y a ese usuario.

[x] Eliminar el proyecto y verificar visualmente que se ejecuta el borrado en cascada (la tarea desaparece automáticamente).