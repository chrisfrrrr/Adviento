# Advent Studio

Editor de calendarios de Adviento sin base de datos. Python 3.10+.

## Ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar
Sube los archivos de esta carpeta (incluyendo .streamlit) a un repositorio de GitHub. En Streamlit Community Cloud selecciona el repositorio y app.py como archivo principal.

## Uso
Configura el título, destinatario, año, tema y fondo. Selecciona cada día, escribe el mensaje, carga fotos y pulsa Agregar fotografías. Revisa la pestaña Vista previa. Descarga el HTML para compartirlo y el JSON para continuar editando posteriormente. El HTML puede publicarse en alojamiento estático; no se publica automáticamente. No publiques fotos privadas en repositorios públicos. Los enlaces externos requieren internet. El bloqueo utiliza la fecha local del navegador y no protege el contenido frente a inspección técnica. El progreso se conserva en localStorage si el navegador lo permite. La sesión de edición no es almacenamiento permanente. Las seis plantillas son variantes cromáticas del mismo diseño.
