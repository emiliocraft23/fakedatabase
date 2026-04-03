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

Nota de seguridad: Este ejemplo es para aprendizaje. En producción asegúrate de usar prácticas fuertes (almacenamiento seguro de contraseñas, validación, rate limiting, HTTPS, etc.).
