# 🚀 BioHacker System 2.0 (CRUD Completo)

Este proyecto es la segunda fase del sistema de métricas de bienestar. Ahora incluye capacidades completas de **Lectura, Actualización y Borrado Lógico (Inhabilitación)**.

## 🌟 Nuevas Funcionalidades
1. **Visualizar Registros:** Tabla interactiva que muestra únicamente los registros activos.
2. **Edición (Update):** Posibilidad de modificar las horas de sueño y estrés.
3. **Inhabilitación (Soft Delete):** Los registros eliminados cambian su estado a `0` para ocultarlos sin perder la integridad de la base de datos.

## ⚙️ Estructura del Proyecto
📁 Proyecto_BioHacker
 ┣ 📜 backend.py
 ┣ 📜 database.sql
 ┣ 📜 README.md
 ┗ 📂 static
   ┗ 📜 frontend.html

## 🚀 Instrucciones de Uso
1. Ejecuta el servidor: `python backend.py`
2. Abre en tu navegador: `http://localhost:5000/static/frontend.html`