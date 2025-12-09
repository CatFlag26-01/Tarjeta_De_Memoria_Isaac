from PyQt5.QtCore import Qt #Necesario para las constantes de alineación
from PyQt5.QtWidgets import * #Necesario para todos los widgets
from random import randint, shuffle #Para elegir una pregunta al azar y mezclar respuestas

class Question(): # Clase para almacenar una pregunta
    "Contiene una pregunta, una respuesta correcta y tres respuestas incorrectas"

    def __init__(self, question, right_answer, wrong1, wrong2, wrong3): #Constructor de la clase
        self.question = question #Texto de la pregunta
        self.right_answer = right_answer
        self.wrong1 = wrong1 # Respuestas incorrectas
        self.wrong2 = wrong2
        self.wrong3 = wrong3

question_list = [] #Lista de preguntas
question_list.append(Question("¿El idioma oficial de Brasil?", "Portugues", "Inglés", "Español", "Brasilero"))
question_list.append(Question("¿Qué color no aparece en la bandera americana?", "Verde", "Rojo", "Blanco", "Azul"))
question_list.append(Question("¿Casa tradicional del pueblo Yakut?", 'Yurta', 'Urasa', 'Igloo', 'Khata'))
question_list.append(Question("¿Cuál es la capital de Australia?", 'Canberra', 'Sídney', 'Melbourne', 'Brisbane'))
question_list.append(Question("¿Cuál es el río más largo del mundo?", 'Nilo', 'Amazonas', 'Yangtsé', 'Misisipi'))
question_list.append(Question("¿En qué año llegó el hombre a la luna?", '1969', '1959', '1979', '1989'))
question_list.append(Question("¿Cuál es el elemento químico con el símbolo 'O'?", 'Oxígeno', 'Oro', 'Plata', 'Hidrógeno'))
question_list.append(Question("¿Quién pintó la Mona Lisa?", 'Leonardo da Vinci', 'Pablo Picasso', 'Vincent van Gogh', 'Claude Monet'))
question_list.append(Question("¿Cuando empezó la Guerra de Reforma?", '1857', '1833', '1861', '1856'))
question_list.append(Question("¿Quién descubrió América?", 'Cristobal Colón', 'Hernan Córtes', 'Pancho Pantera', 'Abraham Lincoln'))

app = QApplication([]) #Se crea la aplicación de PyQt5

btn_OK = QPushButton('Reply') #El botón de respuesta #Texto del botón
lb_Question = QLabel('¡La pregunta más difícil del mundo!') #El texto de la pregunta #Texto de la pregunta

RadioGroupBox = QGroupBox("Opciones de respuesta") #Grupo en pantalla de botones radio #Panel con opciones de respuesta

rbtn_1 = QRadioButton('Opción 1') #Botón de opciones de las respuestas
rbtn_2 = QRadioButton('Opción 2')
rbtn_3 = QRadioButton('Opción 3')
rbtn_4 = QRadioButton('Opción 4')

RadioGroup = QButtonGroup() #Este el  un grupo de botones radio para controlar su comportamiento
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)    
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout() #Guías verticales entro de una horizontal
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rbtn_1) #Opciones de dos respuestas en la primera columna
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3) #Dos opciones de respuestas en la segunda columna
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2) 
layout_ans1.addLayout(layout_ans3) #Columnas colocadas en un linea

RadioGroupBox.setLayout(layout_ans1) #El 'panel' con opciones de respuesta está linea

AnsGroupBox = QGroupBox("Resultado de la respuesta") #Grupo en pantalla del resultado de la respuesta #Panel con el resultado de la respuesta
lb_Result = QLabel('are you right or no?') #Aquí se escribirá si está en lo cierto o no
lb_Correct = QLabel('¡La respuesta estará aquí!') #Aquí se escribirá la respuesta correcta

layout_res = QVBoxLayout() #Diseño vertical del panel de respuestas
layout_res.addWidget(lb_Result, alignment=(Qt.AlignLeft | Qt.AlignTop)) #Alinear el texto del resultado a la izquierda y arriba
layout_res.addWidget(lb_Correct, alignment=Qt.AlignHCenter, stretch=2) #Centrar la respuesta correcta
AnsGroupBox.setLayout(layout_res) 
layout_line1 = QHBoxLayout() #Pregunta
layout_line2 = QHBoxLayout() #Opciones de respuesta o resultado
layout_line3 = QHBoxLayout() #Botón 'Responder'

layout_line1.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter)) #Centrar la pregunta en la línea
layout_line2.addWidget(RadioGroupBox) #Agregar el panel de opciones de respuesta a la línea de diseño
layout_line2.addWidget(AnsGroupBox) #Agregar el panel de resultados a la línea de diseño
AnsGroupBox.hide() #Ocultar el panel de respuestas, el panel de preguntas primero debe estar visible
layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=2) #El botón debe ser grande

layout_line3.addStretch(1) #Espaciador a la derecha del botón

layout_card = QVBoxLayout() #Diseño general de la tarjeta de memoria

layout_card.addLayout(layout_line1, stretch=2) #Agregar los tres diseños de línea al diseño general
layout_card.addLayout(layout_line2, stretch=8) 
layout_card.addStretch(1) #Agregar un espaciador entre el contenido y el botón
layout_card.addLayout(layout_line3, stretch=1) 
layout_card.addStretch(1) #Agregar un espaciador debajo del botón
layout_card.setSpacing(5) #Espaciado entre los elementos del contenido

def show_result(): #En esta función, mostramos el panel de resultados y ocultamos el panel de preguntas
    "Muestra el panel de opiniones"
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Próxima pregunta')

def show_question(): #En esta función, mostramos el panel de preguntas y ocultamos el panel de respuestas
    "Muestra el panel de pregunta"
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Respuesta')
    RadioGroup.setExclusive(False) #Se eliminaron las restricciones para restablecer la opción de botón radio
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True) #Devolvió las restricciones, ahora solo se puede seleccionar un botónde opcion

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]  

def ask(q: Question): # Función para hacer una pregunta
    "La función escribe los valores de la pregunta y las respuestas en los widgets correspondientes, al mismo tiempo, las opciones de respuesta se mezclan"
    shuffle(answers) #Mezclar la lista de botonesm ahora es al azar del primero de la lista
    answers[0].setText(q.right_answer) #Rellenar el primer elemento de la lista con la respuesta correcta, resto con las incorrectas
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_Question.setText(q.question) #Pregunta
    lb_Correct.setText(q.right_answer) #Respuesta
    show_question() #Mostrar el panel de preguntas

def show_corect(res): # Función para mostrar si la respuesta es correcta o no
    "Mostrar el resultado - establecer el texto pasado a la inscripción resultado y mostrar el panel de respuestas"
    lb_Result.setText(res) #Texto del resultado
    show_result() #Mostrar el panel de respuestas

def check_answer(): # Función para comprobar la respuesta   
    "Sí se elige cualquier opción de respuesta, tenemos que comprobar y mostrar la pantalla de respuestas"
    if answers[0].isChecked(): #Respuesta correcta
        show_corect('¡Correcto!')
        window.score += 1
        print('Estadísticas: \n - Preguntas totales: ', window.total, '\n - Preguntas correctas: ', window.score)
        print('Calificación: ', ((window.score/window.total*100)), '%')
    else: #Respuesta incorrecta
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_corect('¡Respuesta Incorrecto!')
            print('Calificación: ', ((window.score/window.total*100)), '%')

def next_question(): # Función para la siguiente pregunta
    "Hace una pregunta aleatoria desde la lista"
    
    window.total += 1
    print('Estadísticas: \n - Preguntas totales: ', window.total, '\n - Preguntas correctas: ', window.score)
    cur_question = randint(0, len(question_list) - 1) #Elegir una pregunta al azar de la lista
    q = question_list[cur_question] #Obtener la pregunta de la lista
    ask(q) #Pasar la pregunta a la función ask para mostrarla en la interfaz 

def click_OK(): # Función para el botón de respuesta
    "Determina si se muestra otra pregunta o se comprueba la respuesta actual"

    if btn_OK.text() == 'Respuesta':
        check_answer() #Comprobar la respuesta
    else:
        next_question() #Siguiente pregunta

window = QWidget() #Crear la ventana principal
window.setLayout(layout_card) #Establecer el diseño de la ventana principal
window.setWindowTitle('Tarjeta de memoria') #Título de la ventana

btn_OK.clicked.connect(click_OK) #Al hacer clic en el botón de respuesta, se ejecuta la función click_OK

window.score = 0 #Puntuación inicial
window.total = 0 #Número total de preguntas respondidas
next_question() #Primera pregunta
window.resize(400, 300) #Tamaño de la ventana
window.show() #Mostrar la ventana
app.exec_() #Ejecutar la aplicación de PyQt5
