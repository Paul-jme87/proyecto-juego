# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:03:57 2026

@author: Lenovo
"""

import random

palabras = ["python", "codigo", "bucle", "variable", "funcion"]
palabra_secreta = random.choice(palabras)
letras_adivinadas = set()
letras_probadas = set()
intentos = 6

while intentos > 0:
    tablero = " ".join(
        letra if letra in letras_adivinadas else "_"
        for letra in palabra_secreta
    )
    print(f"\nPalabra: {tablero} | Intentos: {intentos}")

    if set(palabra_secreta).issubset(letras_adivinadas):
        print("¡Ganaste! Adivinaste la palabra.")
        break

    letra = input("Ingresa una letra: ").lower().strip()

    if len(letra) != 1 or not letra.isalpha():
        print("Escribe una sola letra.")
        continue

    if letra in letras_probadas:
        print("Ya probaste esa letra.")
        continue

    letras_probadas.add(letra)

    if letra in palabra_secreta:
        letras_adivinadas.add(letra)
        print("¡Bien! La letra está en la palabra.")
    else:
        intentos -= 1
        print("No está en la palabra.")
else:
    print(f"\nTe quedaste sin intentos. La palabra era: {palabra_secreta}")
