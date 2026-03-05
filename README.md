# TaskTracker 🏎️

Proyecto de ejemplo para entrevistas: un **Task Tracker moderno** con Django + DRF, diseño inspirado en F1 y UI responsive.

## ✨ Features

- 🎨 Diseño moderno inspirado en F1 (rojo, negro, blanco)
- 🌙 Dark mode con persistencia
- 📱 Completamente responsive (mobile-first)
- ⚡ Animaciones suaves y transiciones
- 🔐 Autenticación completa
- 📊 Dashboard con cards interactivas y estadísticas
- 🔍 Búsqueda avanzada y filtros (estado, proyecto)
- 📋 Carruseles por estado (Kanban-style)
- 👥 Work Units / Teams (asignación grupal de tareas)
- 🎯 API REST completa con Django REST Framework

## 🚀 Quick Start (Windows PowerShell)

### 1. Instalar dependencias

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Setup base de datos

```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 3. Correr servidor

```powershell
python manage.py runserver
```

Visita: **http://127.0.0.1:8000/**

## 🎨 Design System

- **Colores principales:** Rojo F1 (#ff1801), Negro (#15151e), Blanco
- **Tipografía:** Inter (Google Fonts)
- **Framework CSS:** Tailwind CDN
- **Icons:** SVG inline optimizados

## 📱 Screenshots

- Diseño responsive con grid adaptable
- Dark mode con toggle persistente
- Formularios modernos con validación
- Cards con hover effects y animaciones

## 🔧 Tech Stack

- **Backend:** Django 4.2
- **API:** Django REST Framework 3.14
- **Frontend:** Tailwind CSS + Vanilla JS
- **Database:** SQLite (dev) / PostgreSQL (prod-ready)

