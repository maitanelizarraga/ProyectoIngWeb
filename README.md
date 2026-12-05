# Derecho a entender

Diccionario jurídico en lenguaje claro (castellano y euskera), hecho con Django y PostgreSQL (Neon).
Proyecto de Ingeniería Web, Universidad de Deusto.

## Puesta en marcha

1. Crear y activar el entorno virtual:

       python -m venv venv
       venv\Scripts\activate          (Windows)
       source venv/bin/activate       (Linux / Mac)

2. Instalar las dependencias:

       pip install -r requirements.txt

3. Comprobar que existe el archivo `.env` en la raíz del proyecto (junto a `manage.py`).
   Contiene las variables PGHOST, PGDATABASE, PGUSER, PGPASSWORD, PGPORT y DJANGO_SECRET_KEY.
   Las credenciales no están escritas en el código: `settings.py` las lee de este archivo.

4. Crear las tablas en la base de datos:

       python manage.py migrate

5. Cargar los datos de ejemplo (solo si la base de datos está vacía):

       python manage.py cargar_terminos
       python manage.py cargar_euskera

6. Crear un usuario administrador (para entrar en /admin/):

       python manage.py createsuperuser

7. Arrancar el servidor y abrir http://127.0.0.1:8000/

       python manage.py runserver

## Páginas principales

- `/` portada
- `/inicio/` inicio
- `/diccionario/` diccionario (buscador, filtro por rama, castellano y euskera)
- `/addPalabra/` formulario para sugerir una palabra (con AJAX)
- `/sugerencias/` listado de sugerencias (ver, editar y eliminar)
- `/ramasDerecho/`, `/galeria/`, `/nuevas/`
- `/admin/` administración de Django