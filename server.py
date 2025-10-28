#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
import argparse
from urllib.parse import parse_qs

try:
    from pregunta import build_story
except Exception:
    build_story = None  # type: ignore


ROOT = os.path.dirname(os.path.abspath(__file__))
PAGINA_DIR = os.path.join(ROOT, "pagina")


def read_file_bytes(path: str) -> bytes:
    with open(path, "rb") as f:
        return f.read()


def guess_content_type(path: str) -> str:
    if path.endswith(".html"):
        return "text/html; charset=utf-8"
    if path.endswith(".css"):
        return "text/css; charset=utf-8"
    if path.endswith(".js"):
        return "application/javascript; charset=utf-8"
    if path.endswith(".png"):
        return "image/png"
    if path.endswith(".jpg") or path.endswith(".jpeg"):
        return "image/jpeg"
    if path.endswith(".svg"):
        return "image/svg+xml"
    return "text/plain; charset=utf-8"


def render_layout(title: str, body_html: str) -> bytes:
    css_path = "/pagina/index.css"
    html = f"""<!DOCTYPE html>
<html lang=\"es\">
<head>
  <meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n<title>{title}</title>
  <link rel=\"stylesheet\" href=\"{css_path}\">\n</head>
<body>
  <main class=\"container\">{body_html}</main>
</body>
</html>"""
    return html.encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:  # quieter server
        sys.stderr.write("%s - - [%s] " % (self.address_string(), self.log_date_time_string()))
        sys.stderr.write((fmt % args) + "\n")

    # === Helpers ===
    def _send_bytes(self, content: bytes, code: int = 200, content_type: str = "text/plain; charset=utf-8") -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def _send_html(self, html_bytes: bytes, code: int = 200) -> None:
        self._send_bytes(html_bytes, code=code, content_type="text/html; charset=utf-8")

    # === Routing ===
    def do_GET(self) -> None:  # noqa: N802 (compat name)
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            index_path = os.path.join(PAGINA_DIR, "index.html")
            if os.path.exists(index_path):
                content = read_file_bytes(index_path)
                self._send_bytes(content, content_type="text/html; charset=utf-8")
                return
            self._send_html(render_layout("Inicio", "<h1>Falta pagina/index.html</h1>"), code=200)
            return

        if path.startswith("/pagina/"):
            fs_path = os.path.join(ROOT, path.lstrip("/\\"))
            if os.path.commonpath([PAGINA_DIR, fs_path]) != PAGINA_DIR:
                self._send_html(render_layout("Error", "<p>Ruta no permitida.</p>"), code=403)
                return
            if os.path.exists(fs_path) and os.path.isfile(fs_path):
                self._send_bytes(read_file_bytes(fs_path), content_type=guess_content_type(fs_path))
                return
            self._send_html(render_layout("No encontrado", "<p>Archivo no encontrado.</p>"), code=404)
            return

        if path == "/favicon.ico":
            self._send_bytes(b"", content_type="image/x-icon")
            return

        if path == "/planear-cita":
            body = (
                "<section class=\"card center\">"
                "<div class=\"emoji\">📅</div>"
                "<h1>Primer release: nuestra cita</h1>"
                "<p>Ideas: parque + helado, maratón de tu serie favorita, o una cena casera con playlist.</p>"
                "<div class=\"actions center\">"
                "<a class=\"btn\" href=\"/\">Volver al dashboard</a>"
                "</div>"
                "</section>"
            )
            self._send_html(render_layout("Planear cita", body), code=200)
            return

        self._send_html(render_layout("No encontrado", "<p>Ruta no encontrada.</p>"), code=404)

    def do_POST(self) -> None:  # noqa: N802 (compat name)
        length = int(self.headers.get("Content-Length", "0") or 0)
        raw = self.rfile.read(length)
        try:
            data = parse_qs(raw.decode("utf-8"))
        except Exception:
            data = {}

        path = self.path.split("?")[0]

        if path == "/preguntar":
            nombre = (data.get("nombre", [""]) or [""])[0].strip() or "Amor"
            yo = (data.get("yo", [""]) or [""])[0].strip() or None

            if build_story is None:
                body = (
                    "<h1>Error</h1><p>No pude importar 'pregunta.build_story'. "
                    "Asegúrate de ejecutar desde la carpeta del proyecto.</p>"
                )
                self._send_html(render_layout("Error", body), code=500)
                return

            story = build_story(nombre, yo)
            # Logs personalizados
            lines = [
                "$ npx love init --pair \"Tú+Yo\"",
                "Resolviendo paquetes: paciencia@^∞, detalles@latest, abrazos@stable…",
                "Running unit tests… 100% ✅",
                "Running e2e dates… 3/3 ✅",
                "Security scan: drama LOW, celos LOW, comunicación HIGH ✅",
                "Dockerizing feelings… image: love:1.0",
                "kubectl apply -f relationship.yaml … done",
                "STATUS: Ready | ENDPOINT: /salir-contigo",
            ]
            console_html = "\n".join(
                f"<div class=\"line\">{line}</div>" for line in lines
            )

            body = f"""
              <section class=\"card\">
                <h1>Solicitud de Pull Request</h1>
                <div class=\"console\">{console_html}</div>
                <p class=\"saludo\">Hola {nombre}.</p>
                <p class=\"pregunta\">Build verde, cobertura al 100%. ¿Deployamos una relación en producción?</p>
                <div class=\"actions\">
                  <form method=\"post\" action=\"/respuesta\" class=\"inline\">\n<input type=\"hidden\" name=\"decision\" value=\"si\">\n<input type=\"hidden\" name=\"nombre\" value=\"{nombre}\">\n<input type=\"hidden\" name=\"yo\" value=\"{yo or ''}\">\n<button class=\"btn primary\">Sí</button></form>
                  <form method=\"post\" action=\"/respuesta\" class=\"inline\">\n<input type=\"hidden\" name=\"decision\" value=\"no\">\n<input type=\"hidden\" name=\"nombre\" value=\"{nombre}\">\n<input type=\"hidden\" name=\"yo\" value=\"{yo or ''}\">\n<button class=\"btn\">No</button></form>
                </div>
              </section>
            """
            body += """
            <script>
              (function(){
                const actions = document.querySelector('.actions');
                if (!actions) return;
                const forms = actions.querySelectorAll('form');
                if (forms.length < 2) return;
                const yesBtn = actions.querySelector('.btn.primary');
                if (yesBtn) yesBtn.textContent = 'Hacer merge';
                const noForm = forms[1];
                const btnNo = noForm.querySelector('button');
                if (!btnNo) return;
                btnNo.textContent = 'Cerrar PR';
                btnNo.title = 'Prometo abrir un issue para mejorar en la próxima iteración.';
                noForm.id = 'no-form';
                btnNo.id = 'btn-no';

                const pad = 6;
                actions.style.position = 'relative';
                actions.style.minHeight = '80px';
                noForm.style.position = 'absolute';

                function randomInt(min, max){ return Math.floor(Math.random() * (max - min + 1)) + min; }
                function moveNo(){
                  const rect = actions.getBoundingClientRect();
                  const btnRect = btnNo.getBoundingClientRect();
                  const maxX = Math.max(0, rect.width - btnRect.width - pad*2);
                  const maxY = Math.max(0, rect.height - btnRect.height - pad*2);
                  const x = randomInt(pad, Math.max(pad, Math.floor(maxX)));
                  const y = randomInt(pad, Math.max(pad, Math.floor(maxY)));
                  noForm.style.transform = `translate(${x}px, ${y}px)`;
                }

                let attempts = 0;
                function dodge(e){
                  attempts += 1;
                  if (attempts < 3) {
                    e.preventDefault();
                    e.stopPropagation();
                    moveNo();
                  }
                }

                function handleNoClick(e){
                  if (attempts < 3) { e.preventDefault(); moveNo(); return; }
                  e.preventDefault();
                  const ok = window.confirm('Este Pull Request no se tomará como válido y seguiremos iterando hasta completarlo con éxito. ¿Deseas cerrar el PR?');
                  if (ok) {
                    alert('Gracias por tu honestidad.');
                    noForm.submit();
                  }
                }

                btnNo.addEventListener('pointerenter', dodge);
                btnNo.addEventListener('pointerdown', dodge);
                btnNo.addEventListener('touchstart', dodge, {passive:false});
                btnNo.addEventListener('click', handleNoClick);

                // Accesibilidad: ESC permite decir No con confirmación
                document.addEventListener('keydown', function(e){
                  if (e.key === 'Escape') {
                    const ok = window.confirm('Este Pull Request no se tomará como válido y seguiremos iterando hasta completarlo con éxito. ¿Deseas cerrar el PR?');
                    if (ok) { alert('Gracias por tu honestidad.'); noForm.submit(); }
                  }
                });

                moveNo();
              })();
            </script>
            """
            self._send_html(render_layout("La gran pregunta", body), code=200)
            return

        if path == "/respuesta":
            decision = (data.get("decision", [""]) or [""])[0].strip().lower()
            nombre = (data.get("nombre", [""]) or [""])[0].strip() or "Amor"
            # Respuesta mejorada con CTAs
            if True:
                if decision == "si":
                    body = f"""
                      <section class=\"card center\">\n                        <div class=\"emoji\">❤️</div>\n                        <h1>¡Pull Request aceptado!</h1>\n                        <h2 class=\"subtitle\">¡Merge completado! ❤️</h2>\n                        <p>Gracias por decir que sí, {nombre}. Prometo uptime alto, soporte 24/7 y releases de momentos bonitos.</p>\n                        <p>El pipeline del amor quedó verde. Próximo job: planear nuestra primera (o próxima) cita.</p>\n                        <div class=\"actions center\">\n                          <a class=\"btn\" href=\"/\">Volver al dashboard</a>\n                          <a class=\"btn primary\" href=\"/planear-cita\">Crear primer release (planear cita)</a>\n                        </div>\n                      </section>
                    """
                else:
                    body = f"""
                      <section class=\"card center\">\n                        <div class=\"emoji\">🤝</div>\n                        <h1>Pull Request no aceptado (por ahora)</h1>\n                        <p>Gracias por tu honestidad, {nombre}. Este PR no se tomará como válido y seguiremos iterando hasta lograrlo con éxito.</p>\n                        <div class=\"actions center\">\n                          <a class=\"btn\" href=\"/\">Volver al dashboard</a>\n                        </div>\n                      </section>
                    """
                self._send_html(render_layout("Respuesta", body), code=200)
                return

            if decision == "si":
                body = f"""
                  <section class=\"card center\">
                    <div class=\"emoji\">❤️</div>
                    <h1>¡Pull Request aceptado!</h1>
                    <p>Gracias por decir que sí, {nombre}. Prometo uptime alto y soporte 24/7.</p>
                    <a class=\"link\" href=\"/\">Volver al inicio</a>
                  </section>
                """
            else:
                body = f"""
                  <section class=\"card center\">
                    <div class=\"emoji\">🤝</div>
                    <h1>Gracias por tu honestidad</h1>
                    <p>Aprecio mucho tu respuesta, {nombre}. Si quieres, seguimos como amigos.</p>
                    <a class=\"link\" href=\"/\">Volver al inicio</a>
                  </section>
                """
            self._send_html(render_layout("Respuesta", body), code=200)
            return

        self._send_html(render_layout("No encontrado", "<p>Ruta no encontrada.</p>"), code=404)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Servidor web sencillo para la pregunta")
    parser.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"), help="Host/IP a enlazar (0.0.0.0 para LAN)")
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8000")), help="Puerto a usar")
    args = parser.parse_args(argv)

    host = args.host
    port = args.port

    httpd = HTTPServer((host, port), Handler)
    print(f"Servidor escuchando en http://{host}:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nDetenido por el usuario.")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
