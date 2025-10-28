# Solicitud de Pull Request — Web + Python

Proyecto sencillo para hacer “la gran pregunta” con estética dev (build, tests y deploy), servido con Python puro (sin dependencias externas) y una página HTML/CSS minimalista.

## Demo rápida

1) Requisitos: Python 3.9+ (probado en Windows)
2) Ejecutar el servidor local:

```
python server.py --host 127.0.0.1 --port 8000
```

3) Abrir en el navegador:

```
http://127.0.0.1:8000/
```

## Compartir en la misma red (LAN)

- Inicia el server enlazando a todas las interfaces:

```
python server.py --host 0.0.0.0 --port 8000
```

- Obtén tu IP local con `ipconfig` y comparte la URL:

```
http://<TU-IP-LAN>:8000/
```

- Si Windows pregunta por el Firewall, permite el acceso en la red que corresponda.

## Compartir por Internet (túnel temporal)

Opción recomendada: Cloudflared

- Instalar (PowerShell):

```
winget install Cloudflare.cloudflared
```

- Si no se reconoce el comando tras instalar, abre una nueva ventana de PowerShell o ejecuta por ruta completa:

```
& "C:\\Program Files\\Cloudflare\\cloudflared\\cloudflared.exe" --version
```

- Con el server local corriendo en `127.0.0.1:8000`, abre el túnel:

```
cloudflared tunnel --url http://127.0.0.1:8000/
```

Se mostrará una URL pública `https://*.trycloudflare.com` para compartir mientras la consola esté abierta.

Alternativas: Ngrok (`ngrok http 8000`) o LocalTunnel (`npx localtunnel --port 8000`).

## Funcionalidades

- Formulario inicial con un solo campo: “Escribe tu nombre”.
- Consola con logs personalizados del “pipeline” del amor.
- Pregunta: “Hola {nombre}. Build verde, cobertura al 100%. ¿Deployamos una relación en producción?”
- Botones:
  - `Hacer merge` → Acepta.
  - `Cerrar PR` (tooltip: “Prometo abrir un issue para mejorar en la próxima iteración.”) → Botón “travieso” que intenta escapar y luego pide confirmación. La tecla `Esc` permite seleccionar No con confirmación (accesible).
- Respuesta si acepta:
  - Título “¡Pull Request aceptado!” + variante “¡Merge completado! ❤️”.
  - Mensajes de cierre y CTAs: “Volver al dashboard” y “Crear primer release (planear cita)”.
- Respuesta si no acepta:
  - Mensaje respetuoso indicando que se seguirá iterando, con CTA “Volver al dashboard”.
- Ruta extra: `/planear-cita` con ideas para el “primer release”.

## Estructura

- `server.py` — Servidor HTTP (estándar) y plantillas HTML embebidas.
  - GET: `/` (página inicial), `/pagina/*` (estáticos), `/planear-cita` (ideas), `favicon.ico`.
  - POST: `/preguntar` (muestra logs/pregunta), `/respuesta` (pantallas de confirmación).
- `pagina/index.html` — Formulario inicial y maquetación base.
- `pagina/index.css` — Estilos (tema oscuro, consola, botones, tarjetas).
- `pregunta.py` — Script original (CLI/GUI). Se usa la función `build_story` para generar narrativa reutilizable.

## Personalización

- Textos y logs: edítalos en `server.py`. Busca el bloque comentado “Logs personalizados” en la ruta `/preguntar`.
- Desactivar el “botón No travieso”: elimina o comenta el bloque `<script> … </script>` que se agrega al final del contenido de `/preguntar`.
- Cambiar estilos: edita `pagina/index.css` (variables de color en `:root`).

## Variables/flags útiles

- `server.py` acepta:
  - `--host` (por defecto `127.0.0.1`; usa `0.0.0.0` para LAN)
  - `--port` (por defecto `8000`)
- También puedes usar variables de entorno: `HOST` y `PORT`.

## Notas

- No requiere instalar paquetes Python.
- En Windows, si `cloudflared` no se reconoce tras instalar con `winget`, abre una nueva consola o agrega manualmente `C:\\Program Files\\Cloudflare\\cloudflared` al `PATH` del usuario.

