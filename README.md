# API de Login mínima (FastAPI + sqlmodel)

Pequeña API REST que valida usuario/contraseña contra una base de datos embebida creada al iniciar la aplicación.

Requisitos
- Python 3.10+
- pip

Instalación

```bash
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Ejecutar

```bash
uvicorn main:app --reload
```

Usuario por defecto (creado al iniciar):
- usuario: `alice`
- contraseña: `secret`

Endpoints
- `POST /login` — JSON `{ "username": "...", "password": "..." }`.

Ejemplos

Bash / Linux / macOS:

```bash
curl -X POST "http://127.0.0.1:8000/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"secret"}'
```

PowerShell (Windows):

```powershell
curl -Method POST -Uri http://127.0.0.1:8000/login -ContentType 'application/json' -Body '{"username":"alice","password":"secret"}'
```

Respuesta exitosa (ejemplo):

```json
{"success":true,"message":"Login successful","user":{"id":1,"username":"alice"}}
```









# Solución de Errores: Incompatibilidad entre Passlib y Bcrypt

## El Problema
Al intentar levantar el servidor con Uvicorn, la terminal detiene la ejecución y arroja el siguiente error:
> `(trapped) error reading bcrypt version`

**Causa técnica:**
Ocurre por un choque de versiones entre librerías. Al instalar la dependencia mediante `passlib[bcrypt]`, el gestor de paquetes (`pip`) descarga automáticamente la versión más reciente del algoritmo `bcrypt` (versión 4.0 o superior). El problema radica en que la librería `passlib` no ha recibido actualizaciones recientes y no es compatible con el motor interno de las versiones 4.x de bcrypt, provocando un colapso en el inicio de la aplicación.

## 🛠️ La Solución
Para resolver este conflicto, es necesario hacer un *downgrade* (bajar la versión) de `bcrypt` a una versión específica con la que `passlib` sí pueda interactuar correctamente (la versión `3.2.2`), la cual sigue siendo segura para el manejo de credenciales.

### Pasos para replicar la solución:

1. **Detener el servidor:** Si el proceso quedó colgado, presiona `Ctrl + C` en la terminal.
2. **Forzar la versión de bcrypt:** Con el entorno virtual activado, ejecuta:
   ```bash
   pip install bcrypt==3.2.2
