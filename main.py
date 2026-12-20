from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "La mayoría de las personas que sufren adicción tecnológica experimentan un fuerte estrés cuando se encuentran fuera del área de cobertura de la red o no pueden utilizar sus dispositivos.",
    "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.",
    "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación científica moderna.",
    "Según un estudio de 2019, más del 60% de las personas responden a mensajes de trabajo en sus smartphones en los 15 minutos siguientes a salir del trabajo."
]

@app.route("/")
def home():
    return '''
    <h1>Datos interesantes sobre el uso de tecnologia.</h1>
    <p><a href="/random_fact">Ver un dato aleatorio</a></p>
    <p><a href="/info">Mas informacion sobre el tema</a></p>
    '''

@app.route("/random_fact")
def random_fact():
    return f'''
    <h1>Dato aleatori:</h1>
    <p>{random.choice(facts_list)}</p>
    <p><a href="/random_fact">Ver otro dato aleatorio</a></p>
    <p><a href="/info">Mas informacion sobre el tema</a></p>
    <p><a href="/">Volver al inicio</a></p>
    '''

@app.route("/info")
def info():
    return '''
    <h1>¿Cómo evitar la dependencia tecnológica?</h1>
    <p>La tecnología es muy util, pero es importante usarla con equilibrio. Aquí tienes algunas recomendaciones:</p>
    <ul>
        <li>Ajustar el entorno: silenciar notificaciones no urgentes y fijar horarios o zonas libres de pantallas (como comidas y antes de dormir).</li>
        <li>Recuperar fricción útil: probar resolver consignas o leer un rato antes de acudir a un atajo digital.</li>
        <li>Ampliar el ocio fuera de línea: sumar deporte, encuentros cara a cara o actividades manuales.</li>
    </ul>
    <p><a href="/random_fact">Ir a datos aleatorios</a></p>
    <p><a href="/">Volver al inicio</a></p>
    '''

app.run(debug=True)