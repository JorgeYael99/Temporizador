#!/usr/bin/env python3
"""
Temporizador de terminal sencillo.

Uso:
  - Puedes introducir tiempos en varios formatos:
    * "15m" o "15min" -> 15 minutos
    * "90s" -> 90 segundos
    * "1h30m" -> 1 hora 30 minutos
    * "5:30" -> 5 minutos 30 segundos
    * "1:02:30" -> 1 hora 2 minutos 30 segundos
    * "15" -> 15 minutos (valor sin sufijo se interpreta como minutos)
  - Ejecuta: python3 temporizador.py
"""

import re
import time
import sys

def parse_time(s: str) -> int:
    s = s.strip().lower()
    if not s:
        raise ValueError("Entrada vacía")

    # Formato con ":" -> hh:mm:ss o mm:ss o ss
    if ":" in s:
        parts = s.split(":")
        parts = [p.strip() for p in parts]
        if not all(p.isdigit() for p in parts):
            raise ValueError("Formato con ':' inválido. Usa hh:mm:ss, mm:ss o ss.")
        parts = [int(p) for p in parts]
        if len(parts) == 1:
            return parts[0]
        elif len(parts) == 2:
            minutes, seconds = parts
            return minutes * 60 + seconds
        elif len(parts) == 3:
            hours, minutes, seconds = parts
            return hours * 3600 + minutes * 60 + seconds
        else:
            raise ValueError("Demasiados campos separados por ':'.")
    # Formatos con sufijos como "1h30m20s" o "15m" o "90s"
    m = re.findall(r'(\d+)\s*(h|hr|hour|hours|m|min|minute|minutes|s|sec|second|seconds)?', s)
    if m and any(unit for _, unit in m):
        total = 0
        for num, unit in m:
            n = int(num)
            if unit.startswith('h'):
                total += n * 3600
            elif unit.startswith('m'):
                total += n * 60
            elif unit.startswith('s'):
                total += n
            else:
                # si hay captura sin unidad (rare), lo ignoramos aquí
                pass
        if total == 0:
            raise ValueError("No se pudo interpretar el tiempo. Añade unidades (h, m, s) o usa formato hh:mm:ss.")
        return total

    # Si es sólo un número sin sufijo, lo interpretamos como minutos
    if s.isdigit():
        return int(s) * 60

    raise ValueError("Formato no reconocido. Ejemplos válidos: 15m, 90s, 1:30, 1h30m, 15")

def format_time(seconds: int) -> str:
    if seconds < 0:
        seconds = 0
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60
    if h > 0:
        return f"{h}:{m:02d}:{s:02d}"
    else:
        return f"{m:02d}:{s:02d}"

def countdown(total_seconds: int):
    end_time = time.time() + total_seconds
    try:
        while True:
            remaining = int(round(end_time - time.time()))
            if remaining <= 0:
                # imprimir 00:00 final y salir
                sys.stdout.write("\r" + " " * 30 + "\r")
                sys.stdout.write("00:00\n")
                sys.stdout.flush()
                print("\a", end="")  # beep (puede no sonar en algunos terminales)
                print("¡Tiempo!")
                break
            sys.stdout.write("\r" + format_time(remaining))
            sys.stdout.flush()
            # Dormimos un poco pero recalculamos el tiempo para evitar deriva
            time.sleep(0.2)
    except KeyboardInterrupt:
        sys.stdout.write("\nTemporizador interrumpido por el usuario.\n")

def main():
    print("Temporizador simple (Ctrl+C para cancelar).")
    while True:
        try:
            entrada = input("Introduce el tiempo (ej: 15m, 90s, 1:30, 1h30m o 15): ").strip()
            total = parse_time(entrada)
            if total <= 0:
                print("Introduce un tiempo mayor que 0.")
                continue
            print(f"Iniciando temporizador de {format_time(total)}...")
            countdown(total)
            break
        except ValueError as e:
            print("Entrada inválida:", e)
        except (EOFError, KeyboardInterrupt):
            print("\nSaliendo.")
            break

if __name__ == "__main__":
    main()