# 🏢 Modulo de Afiliaciones WEB - FastAPI

## 📋 Patrones de Diseño Implementados

1. **Singleton** - Database Manager, Logger de Auditoría, JWT Config
2. **Factory** - Creación de diferentes tipos de contratos
3. **Strategy** - Validaciones específicas según tipo de plan
4. **Observer** - Sistema de notificaciones (Email, SMS, Consola)
5. **Repository** - Acceso centralizado a datos
6. **Decorator** - Autenticación y autorización en endpoints

## 🏗️ Estructura del Proyecto

```
proyecto/
├── src/
│   ├── main.py                    # Aplicación principal FastAPI
│   ├── database.py                # 🔵 Singleton: Conexión DB
│   ├── models.py                  # Modelos SQLAlchemy
│   ├── schemas.py                 # Schemas Pydantic
│   │
│   ├── auth/
│   │   ├── router.py              # Endpoints de autenticación
│   │   ├── jwt_config.py          # 🔵 Singleton: JWT Config
│   │   └── decorators.py          # 🔵 Decorator: Auth/Authorization
│   │
│   ├── clientes/
│   │   ├── repository.py          # 🔵 Repository: Clientes
│   │   └── router.py              # Endpoints de clientes
│   │
│   ├── planes/
│   │   ├── repository.py          # 🔵 Repository: Planes
│   │   └── router.py              # Endpoints de planes
│   │
│   ├── contratos/
│   │   ├── factory.py             # 🔵 Factory: Creación contratos
│   │   ├── strategy.py            # 🔵 Strategy: Validaciones
│   │   ├── repository.py          # 🔵 Repository: Contratos
│   │   ├── observer.py            # 🔵 Observer: Notificaciones
│   │   └── router.py              # Endpoints de contratos
│   │
│   └── utils/
│       ├── logger.py              # 🔵 Singleton: Logger Auditoría
│       └── send_email.py          # Utilidad para Resend
│
├── requirements.txt
├── .env.example
├── .env
└── README.md
```

## 🚀 Instalación y Configuración

### 1. Clonar o crear el proyecto

```bash
mkdir comercializacion-planes
cd comercializacion-planes
```

### 2. Crear entorno virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
# Desde la raíz del proyecto
python -m uvicorn src.main:app --reload

# O directamente
python src/main.py
```

La aplicación estará disponible en: `http://localhost:8000`
Documentación interactiva: `http://localhost:8000/docs`


### Modelos de Datos

- **Usuario**: Vendedores y Supervisores
- **Cliente**: Personas que adquieren planes
- **Plan**: Planes disponibles (Bienes y Servicios / Previsión Exequial)
- **Contrato**: Contratos creados
- **Beneficiario**: Beneficiarios opcionales por contrato

## 🔐 Sistema de Roles

- **Vendedor**: Crea clientes y contratos (estado: pendiente)
- **Supervisor**: Aprueba o rechaza contratos

## 📈 Flujo de Comercialización

1. Vendedor se autentica (`POST /auth/login`)
2. Consulta planes disponibles (`GET /planes/{tipo}`)
3. Crea cliente si no existe (`POST /clientes`)
4. Crea contrato (`POST /contratos`) → Estado: **pendiente**
5. 🔔 Notificación al supervisor
6. Supervisor cambia estado (`PUT /contratos/{id}/estado`)
7. 🔔 Si se aprueba, notificación al cliente

## 🎯 Estados del Contrato

- `pendiente`: Recién creado, esperando aprobación
- `aprobado`: Aprobado por supervisor
- `rechazado`: Rechazado por supervisor
- `anulado`: Anulado por supervisor o vendedor