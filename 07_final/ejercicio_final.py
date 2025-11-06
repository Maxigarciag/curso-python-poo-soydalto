from openai import OpenAI

client = OpenAI(api_key="...")

system_init = """Eres un experto en sentimientos y emociones humanas.
Yo te paso mensajes y vos analizás su sentimiento.
Respondé solo con un número de -1 a 1:
-1 = Muy Negativo, 0 = Neutro, 1 = Muy Positivo.
Solo respondé con ints o floats (sin texto)."""

mensajes = [{"role": "system", "content": system_init}]

class Sentimiento:
    def __init__(self, nombre, color):
        self.nombre = nombre
        self.color = color
    
    def __str__(self):
        return f"{self.color}{self.nombre}\x1b[0m"

class AnalizadorSentimientos:
    def __init__(self, rangos):
       self.rangos = rangos
       
    def analizar_sentimiento(self, polaridad):
        for rango, sentimiento in self.rangos:
            if rango[0] <= polaridad <= rango[1]:
                return sentimiento
        return Sentimiento("Desconocido", "\x1b[1;37m")

rangos=[
    ((-1.0, -0.6), Sentimiento("Muy Negativo", "\x1b[1;31m")),
    ((-0.6, -0.2), Sentimiento("Negativo", "\x1b[1;35m")),
    ((-0.2, 0.2), Sentimiento("Neutro", "\x1b[1;34m")),
    ((0.2, 0.6), Sentimiento("Positivo", "\x1b[1;32m")),
    ((0.6, 1.0), Sentimiento("Muy Positivo", "\x1b[1;33m")),
]

analizador = AnalizadorSentimientos(rangos)

while True:
    user_prompt = input("\x1b[1;34mIngresa un mensaje para analizar su sentimiento (o 'salir' para terminar): \x1b[0m")
    if user_prompt.lower() == "salir":
        break

    mensajes.append({"role": "user", "content": user_prompt})

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=mensajes,
        max_tokens=5,
        temperature=0
    )

    respuesta = completion.choices[0].message.content.strip()

    try:
        polaridad = float(respuesta)
        sentimiento = analizador.analizar_sentimiento(polaridad)
        print("\x1b[1;33mEl sentimiento del mensaje es:", sentimiento, "\x1b[0m")
    except ValueError:
        print("\x1b[1;31mError: la respuesta del modelo no fue numérica →", respuesta, "\x1b[0m")

    mensajes.append({"role": "assistant", "content": respuesta})
