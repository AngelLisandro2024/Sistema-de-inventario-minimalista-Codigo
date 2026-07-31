# 📦 Sistema Web Minimalista de Gestión de Inventario

Aplicación web liviana y moderna desarrollada con **Python (Flask)**, **SQLAlchemy** y **Bootstrap 5**. Permite la administración integral de productos en tiempo real, cálculo de valor de inventario, filtrado interactivo en el cliente y generación de plantillas de reporte para impresión en PDF.

El proyecto incluye soporte integrado con `webbrowser` y gestión de rutas absolutas mediante `sys._MEIPASS`, lo que permite empaquetarlo fácilmente como un ejecutable independiente (.EXE) con PyInstaller.

---

## ✨ Características Principales

* **📊 Dashboard de Métricas:** Cálculo automático en tiempo real del stock total acumulado y del valor financiero total del inventario.
* **📦 Gestión CRUD Completa:** Alta de productos, edición modal rápida y eliminación segura de registros.
* **🔍 Buscador Dinámico:** Filtrado instantáneo en la vista principal mediante JavaScript nativo (sin recargas de página).
* **📄 Módulo de Reportes e Impresión PDF:** Vista dedicada formateada para impresión (`@media print`) y generación automatizada de documentos de inventario.
* **⚠️ Indicadores de Stock Bajo:** Alertas visuales dinámicas (badges de color) cuando el stock de un ítem cae por debajo de 5 unidades.
* **🚀 Compatible con PyInstaller:** Estructura preparada para compilarse como binario de escritorio ejecutando Flask en un servidor local `127.0.0.1`.

---

## 🛠️ Stack Tecnológico

* **Backend:** Python 3, Flask 3.0.0
* **ORM / Base de Datos:** Flask-SQLAlchemy 3.1.1 (SQLite3)
* **Frontend:** HTML5, Jinja2, Bootstrap 5, FontAwesome 6, JavaScript (ES6)
* **Reportes:** HTML Print / `pdfkit` 1.0.0

---

## 📁 Estructura del Proyecto

```text
Sistema-de-inventario-minimalista-Codigo/
└── inventario/
    ├── templates/
    │   ├── index.html        # Vista principal (Dashboard, Tabla CRUD, Modales y Buscador)
    │   └── reporte_pdf.html  # Plantilla de impresión formateada para reportes PDF
    ├── app.py                # Aplicación Flask, modelos ORM de SQLAlchemy y rutas HTTP
    └── requirements.txt      # Dependencias del proyecto
```
⚙️ Guía de Instalación y Ejecución
Clonar el Repositorio:

Bash

git clone [https://github.com/AngelLisandro2024/Sistema-de-inventario-minimalista-Codigo.git](https://github.com/AngelLisandro2024/Sistema-de-inventario-minimalista-Codigo.git)

cd Sistema-de-inventario-minimalista-Codigo/inventario

Instalar Dependencias:

Bash

pip install -r requirements.txt

Ejecutar la Aplicación:

Bash

python app.py

La aplicación abrirá automáticamente una pestaña en tu navegador predeterminado en http://127.0.0.1:5000 y creará la base de datos inventario.db localmente.

👨‍💻 Sobre el Desarrollador
Ángel Fernández | T.S.U en Informática

Desarrollador de software backend enfocado en soluciones eficientes, arquitectura de bases de datos y desarrollo web con Python.
