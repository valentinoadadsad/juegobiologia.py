def juego_biologia():
    preguntas = [
        {
            "pregunta": "¿Cuál es el órgano encargado de bombear sangre?",
            "opciones": ["1- Pulmón", "2- Corazón", "3- Hígado"],
            "correcta": 2
        },
        {
            "pregunta": "¿Qué proceso realizan las plantas para producir alimento?",
            "opciones": ["1- Digestión", "2- Respiración", "3- Fotosíntesis"],
            "correcta": 3
        },
        {
            "pregunta": "¿Cuántos huesos tiene aproximadamente un adulto?",
            "opciones": ["1- 206", "2- 120", "3- 300"],
            "correcta": 1
        }
    ]

    puntaje = 0

    print("TRIVIA DE BIOLOGÍA")

    for pregunta in preguntas:
        print("\n" + pregunta["pregunta"])

        for opcion in pregunta["opciones"]:
            print(opcion)

        respuesta = int(input("Elegí una opción: "))

        if respuesta == pregunta["correcta"]:
            print("Correcto")
            puntaje += 1
        else:
            print("Incorrecto")

    print("\nPuntaje final:", puntaje)

juego_biologia()
