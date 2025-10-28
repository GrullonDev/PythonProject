#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script interactivo para hacer la gran pregunta como lo haría
un(a) ingeniero(a) de software: con build, tests y deploy 😄.

Modos de uso:
  - CLI (por defecto):
      python pregunta.py --nombre "Ana" --yo "Juan"

  - GUI (ventana):
      python pregunta.py --gui --nombre "Ana" --yo "Juan"

Opciones útiles:
  --travieso  Activa un modo juguetón en la GUI donde el botón "No"
              intenta escaparse (siempre hay una forma de decir que no).
"""

from __future__ import annotations

import argparse
import math
import random
import sys
import time
from typing import Optional


def progress_bar(seconds: float, width: int = 28) -> None:
    start = time.time()
    while True:
        elapsed = time.time() - start
        ratio = min(1.0, elapsed / max(0.001, seconds))
        fill = int(math.floor(width * ratio))
        bar = "█" * fill + "░" * (width - fill)
        print(f"\r[{bar}] {int(ratio * 100):3d}%", end="", flush=True)
        if ratio >= 1.0:
            break
        time.sleep(0.04)
    print("")


def log_step(title: str, duration: float = 1.2) -> None:
    print(f"➡ {title}")
    progress_bar(duration)


def stage_header(title: str) -> None:
    print("\n" + "=" * (len(title) + 8))
    print(f"== {title} ==")
    print("=" * (len(title) + 8))


def ascii_heart() -> str:
    # Un corazón simple usando unicode
    # Nota: evitamos colores para compatibilidad amplia
    return (
        "\n"
        "  ♥  ♥  ♥\n"
        " ♥        ♥\n"
        "♥   ¡SÍ!   ♥\n"
        " ♥        ♥\n"
        "  ♥  ♥  ♥\n"
    )


def ask_cli(nombre: str, yo: Optional[str]) -> int:
    stage_header("Inicializando Proyecto: Relación 1.0")
    log_step("Clonando repositorio de sentimientos…", 0.9)
    log_step("Instalando dependencias: respeto, confianza, risas…", 1.3)
    log_step("Compilando ilusiones…", 0.9)

    stage_header("Ejecutando Test Suite del Corazón")
    for test in (
        "TestCompatibilidad",
        "TestQuímica",
        "TestRisasCompartidas",
        "TestPlanesDeCita",
    ):
        log_step(f"Running {test}", random.uniform(0.6, 1.1))
    print("✓ Todos los tests pasaron")

    stage_header("Deploy a Producción: Tú + Yo")
    log_step("Levantando microservicios de cariño", 0.9)
    log_step("Aplicando migraciones: 'amigos' → 'novios'", 1.1)
    print("🚀 Deploy exitoso\n")

    saludo = f"Hola {nombre}"
    if yo:
        saludo += f", soy {yo}"
    print(saludo + ".")
    print("Después de analizar cuidadosamente todos los logs y pruebas…")
    print(f"Me encantaría preguntarte: {nombre}, ¿te gustaría ser mi novia?\n")

    while True:
        respuesta = input("Responde con [S/N]: ").strip().lower()
        if respuesta in {"s", "si", "sí", "y", "yes"}:
            print("\nPull Request aceptado ✅: 'Tu ❤ + Mi ❤'\n")
            print(ascii_heart())
            print("Gracias por decir que sí. Prometo mantener alta disponibilidad, baja latencia y soporte 24/7.")
            return 0
        if respuesta in {"n", "no"}:
            print("\nGracias por tu honestidad 🙏. Valoro mucho tu respuesta y tu tiempo.")
            print("Si quieres, seguimos como amigos y compañeros de aventuras.")
            return 0
        print("Oops, no entendí tu respuesta. Por favor escribe 'S' o 'N'.")


def run_gui(nombre: str, yo: Optional[str], travieso: bool = False) -> int:
    # Importamos aquí para que no sea requisito en modo CLI
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.title("Solicitud de Pull Request Sentimental")
    root.geometry("520x320")
    root.minsize(480, 300)

    # Texto superior con aire devops
    header = tk.Label(
        root,
        text="CI/CD del corazón ejecutado con éxito.\nTodos los tests pasaron.",
        font=("Segoe UI", 10),
        justify="center",
    )
    header.pack(pady=(16, 6))

    # Mensaje principal
    titulo = tk.Label(
        root,
        text=f"{nombre}, ¿aceptas el PR para ser mi novia?",
        font=("Segoe UI", 13, "bold"),
        wraplength=440,
        justify="center",
    )
    titulo.pack(pady=(8, 12))

    subt = f"Atentamente{', ' + yo if yo else ''}: v1.0.0 (LTS)"
    subtitulo = tk.Label(root, text=subt, font=("Segoe UI", 9), fg="#666")
    subtitulo.pack()

    # Área tipo consola (simulada)
    frame_console = tk.Frame(root, bd=1, relief=tk.SUNKEN)
    frame_console.pack(expand=True, fill=tk.BOTH, padx=14, pady=10)
    console = tk.Text(frame_console, height=6, bg="#0f1419", fg="#e6edf3", insertbackground="#e6edf3")
    console.pack(expand=True, fill=tk.BOTH)
    console.insert(tk.END, "$ git clone feelings.git\n")
    console.insert(tk.END, "$ pip install respeto confianza risas\n")
    console.insert(tk.END, "$ pytest -q\n")
    console.insert(tk.END, "3 passed in 1.23s\n")
    console.insert(tk.END, "$ helm upgrade --install relacion estable\n")
    console.configure(state=tk.DISABLED)

    # Botonera
    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=8)

    def on_yes():
        messagebox.showinfo(
            "Pull Request aceptado",
            "¡Gracias por aceptar!\nPrometo uptime alto y soporte 24/7 ❤",
        )
        root.destroy()

    def on_no():
        # Siempre permitir un 'No' claro y respetuoso
        messagebox.showinfo(
            "Gracias",
            "Gracias por tu honestidad.\nAprecio mucho tu respuesta. 😊",
        )
        root.destroy()

    btn_si = tk.Button(btn_frame, text="Sí", width=12, command=on_yes)
    btn_no = tk.Button(btn_frame, text="No", width=12, command=on_no)
    btn_si.grid(row=0, column=0, padx=10)
    btn_no.grid(row=0, column=1, padx=10)

    if travieso:
        # En modo travieso, el botón "No" intenta moverse, pero sigue siendo alcanzable
        def dodge(event=None):
            # mover dentro del frame con pequeñas variaciones
            new_col = 0 if btn_no.grid_info().get("column") == 1 else 1
            btn_no.grid_configure(column=new_col)
        btn_no.bind("<Enter>", dodge)

        # Asegurar que con teclado siempre se pueda decir No
        root.bind("<Escape>", lambda e: on_no())

    # Accesos rápidos
    root.bind("<Return>", lambda e: on_yes())

    root.mainloop()
    return 0


def build_story(nombre: str, yo: Optional[str]) -> dict:
    """
    Genera un resumen no interactivo de los pasos (para web).

    Devuelve un diccionario con:
      - console_lines: lista de strings tipo "logs"
      - saludo: string de saludo
      - pregunta: string con la gran pregunta
    """
    # Notar: Evitamos sleeps / animaciones en la versión web
    console_lines: list[str] = []

    # Etapa 1: Inicialización
    console_lines.append("== Inicializando Proyecto: Relación 1.0 ==")
    console_lines.append("Clonando repositorio de sentimientos…")
    console_lines.append("Instalando dependencias: respeto, confianza, risas…")
    console_lines.append("Compilando ilusiones…")

    # Etapa 2: Tests
    console_lines.append("== Ejecutando Test Suite del Corazón ==")
    for test in (
        "TestCompatibilidad",
        "TestQuímica",
        "TestRisasCompartidas",
        "TestPlanesDeCita",
    ):
        console_lines.append(f"Running {test}")
    console_lines.append("✔ Todos los tests pasaron")

    # Etapa 3: Deploy
    console_lines.append("== Deploy a Producción: Tú + Yo ==")
    console_lines.append("Levantando microservicios de cariño")
    console_lines.append("Aplicando migraciones: 'amigos' → 'novios'")
    console_lines.append("✅ Deploy exitoso")

    saludo = f"Hola {nombre}"
    if yo:
        saludo += f", soy {yo}."
    else:
        saludo += "."

    pregunta = (
        "Después de analizar cuidadosamente todos los logs y pruebas… "
        f"Me encantaría preguntarte: {nombre}, ¿te gustaría ser mi novia?"
    )

    return {
        "console_lines": console_lines,
        "saludo": saludo,
        "pregunta": pregunta,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Haz la pregunta como un verdadero dev: con tests y deploy",
    )
    p.add_argument("--gui", action="store_true", help="Muestra una interfaz gráfica (Tkinter)")
    p.add_argument("--travieso", action="store_true", help="En GUI, el botón 'No' intenta escaparse")
    p.add_argument("--nombre", type=str, help="Nombre de la chica a quien preguntas")
    p.add_argument("--yo", type=str, help="Tu nombre o apodo (opcional)")
    return p.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    nombre = args.nombre
    yo = args.yo

    if not nombre:
        try:
            nombre = input("¿Cómo te llamas? ").strip() or "Amor"
        except KeyboardInterrupt:
            print("\nCancelado.")
            return 1

    if args.gui:
        try:
            return run_gui(nombre, yo, travieso=args.travieso)
        except Exception as e:
            print(f"No pude abrir la GUI ({e}). Cambio al modo CLI.\n")
            return ask_cli(nombre, yo)
    else:
        return ask_cli(nombre, yo)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
