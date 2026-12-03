# 24 días contigo ♡
Calendario personal de Christian para Natalia Galindo. Diciembre 2026. No incluye editor público, base de datos ni contraseña.

## Publicar
1. Descomprime el ZIP. Crea un repositorio en GitHub (preferiblemente privado si vas a incluir fotos personales).
2. Sube los contenidos de la carpeta, incluidos `.streamlit` y `assets`.
3. En https://share.streamlit.io/ crea una app seleccionando el repositorio, rama `main` y archivo `app.py`. Autoriza acceso al repositorio si es privado.
4. Comparte el enlace resultante. No necesitas Secrets ni servicios externos. Revisa la configuración de visibilidad de la app: si es pública, cualquier persona con acceso al enlace podrá ver las sorpresas disponibles.

## Personalizar
- `sorpresas.json`: contiene las 24 dedicatorias, títulos y un campo `link` opcional (URL https de una canción, video u otro detalle). Edita respetando las comillas JSON.
- `assets/fotos/01/` hasta `assets/fotos/24/`: agrega fotos JPG, JPEG, PNG o WebP. Se ordenan por nombre: `01.jpg`, `02.jpg`, etc. Si no hay fotos, se muestra solo la carta. Usa fotos comprimidas de 1200 px aproximadamente para evitar cargas lentas. No se incluyen fotografías personales de ejemplo.
- La música es una melodía original sintetizada con Web Audio; se activa voluntariamente con el botón superior y no requiere MP3.
- El desbloqueo se calcula en el servidor usando America/Guatemala. Los días futuros no se envían al navegador. Al llegar la medianoche, actualiza la página. Después del 24 de diciembre de 2026, todos los días siguen disponibles. Para otro año cambia `year` en JSON y el texto del encabezado en HTML.
- El progreso se guarda en localStorage cuando el navegador lo permite; no se sincroniza entre equipos. No hay rastreo de visitantes.
- No hay autenticación. Un repositorio público expondría las dedicatorias y fotografías futuras incluso antes de su fecha; usa un repositorio privado si deseas preservar la sorpresa. Una app pública no garantiza privacidad de los contenidos ya desbloqueados.

## Ejecutar localmente
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

El HTML se sirve dentro de un componente Streamlit con desplazamiento. El diseño responde al ancho de pantalla. No se usan fuentes, imágenes ni música externas obligatorias.
