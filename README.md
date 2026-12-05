# Chewie&Us 🐹

PWA para practicar inglés (Kids&Us · Pam&Paul) con Chewie de guía. Hecha por Georgina y su papá.
`https://nnbarboza.github.io/chewieandus/`

## Estructura
- `index.html` — toda la app (HTML + CSS + JS vanilla). `sw.js` + `manifest.json` → PWA.
- `content/index.json` — cursos y unidades. `content/comun.json` — frases de Chewie, tienda de la casa, glosario.
- `content/<curso>/uNN.json` — una unidad: diccionario (`dic`) + lecciones (`pasos`). Se generan con `tools/build_uNN.py`.
- `audio/textos.json` — lista de MP3 que la app espera (`python3 tools/build_textos.py`). Los MP3 van en `audio/<unidad|ui|casa>/<id>.mp3`. Si falta un MP3, la app usa la voz del sistema como apaño.
- `img/chewie/` poses de Chewie · `img/avatares/` avatares (mismos que AventurApp).
- `Code.gs` + `appsscript.json` — backend en el Sheet «Chewie&Us».

## Tipos de juego (`pasos`)
`aprende` (tocar y oír) · `escucha` (oír y elegir imagen) · `parejas` · `frase` (ordenar palabras) · `orden` · `pregunta` (Chewie pregunta) · `dos` (must/mustn't, chore/fun) · `repite` (grabarse y comparar) · `historia`.

## Progreso
- Pipas 🌻 por acierto a la primera, +5 por lección nueva, +1 por grabarse. Se gastan en la casa de Chewie.
- Cofre semanal: 3 lecciones en la semana → +15 🌻 (sin rachas).
- Mochila de Chewie: lo fallado vuelve como repaso espaciado (1, 3, 7, 14 días).
- Sheet: `Usuarios`, `Lecciones` (una fila por lección), `Estado` (JSON por usuario), `Invitados`, `Config`.

## Backend
1. Sheet › Extensiones › Apps Script › pegar `Code.gs`. En Configuración del proyecto marcar «Mostrar appsscript.json» y pegar `appsscript.json`.
2. Ejecutar `setup()`.
3. Implementar › Nueva implementación › Aplicación web (Ejecutar como: yo · Acceso: cualquier usuario) → URL `/exec` en `BACKEND_URL` de `index.html`.
4. Cambios en handlers → Gestionar implementaciones › ✏️ › Versión nueva.

## Voces
Propiedades del script: `TTS_KEY` y `GCP_PROJECT` (las de AventurApp). `probarVoces()` → muestras en Drive. `generarAudios()` → Drive › Chewie&Us voces › audio (repetir hasta «Todo listo»). Descargar la carpeta y subirla a `audio/`.
