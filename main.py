from kivy.app import App #Само приложение
from kivy.uix.screenmanager import ScreenManager, Screen #экраны
from kivy.uix.boxlayout import BoxLayout #Контейнер для виджетов
from kivy.uix.label import Label #Поле для текста
from kivy.uix.button import Button #Кнопка
from kivy.uix.textinput import TextInput #Поле ввода

START_TEXT = """
Давайте проверим ваше сердце!

1. Сядьте на стул.
2. Измерить пульс в течении 15 сек.
3. Запишите значение в поле ниже.
"""

PRACTICE_TEXT = """
Сделайте 30 приседаний за 45 секунд.

Потом измерьте свой пульс два раза:
1. Сразу после присиданий
2. После небольшого отдыха (примерно 1 минута)
"""

data = {'name': "", 'age': 0, 'p1': 0, 'p2': 0, 'p3':0}

def rufie(p1, p2, p3):
    return (4*(p1+p2+p3)-200)/10

def result(index):
    if index < 5:
        return "С вашим сердцем всё отлично!"
    elif index < 10:
        return "С вашим сердцем всё хорошо, но рекомендуем контролировать пульс"
    elif index < 15:
        return "Состояние сердца умеренное, рекомендуем обратиться за консультацией к врачу"
    else:
        return "Плохая динамика, срочно обратитесь к врачу!"

class Start(Screen):
    def __init__(self,**kwargs): 
        super().__init__(**kwargs)
        box = BoxLayout(orientation ="vertical", padding = 10, spacing = 10)

        self.error_label = Label(text = "", color=(1,0,0))
        box.add_widget(self.error_label)

        box.add_widget(Label(text= START_TEXT))

        box.add_widget(Label(text="Введите имя:"))
        self.name_input = TextInput()
        box.add_widget(self.name_input)

        box.add_widget(Label(text="Введите ваш возраст:"))
        self.age_input = TextInput()
        box.add_widget(self.age_input)

        box.add_widget(Label(text="Укажите ваш текущий пульс"))
        self.p1_input = TextInput()
        box.add_widget(self.p1_input)

        btn = Button(text="Далее")
        btn.on_press = self.next_screen
        box.add_widget(btn)

        self.add_widget(box)

    def next_screen(self):
        try :
            data['name'] = self.name_input.text
            data['age'] = int(self.age_input.text)
            data['p1'] = int(self.p1_input.text)
            self.manager.current='practice'
        except:
            self.error_label.text = "Не верно введены данные, попробуйте заново"

class Practice(Screen):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        box = BoxLayout(orientation ="vertical", padding = 10, spacing = 10)

        self.error_label = Label(text = "", color=(1,0,0))
        box.add_widget(self.error_label)

        box.add_widget(Label(text= PRACTICE_TEXT))

        box.add_widget(Label(text="Укажите ваш пульс сразу после нагрузки"))
        self.p2_input = TextInput()
        box.add_widget(self.p2_input)

        box.add_widget(Label(text="Укажите ваш пульс после минутного отдыха"))
        self.p3_input = TextInput()
        box.add_widget(self.p3_input)

        btn = Button(text="Далее")
        btn.on_press = self.next_screen
        box.add_widget(btn)

        self.add_widget(box)
        
    def next_screen(self):
        try :
            data['p2'] = int(self.p2_input.text)
            data['p3'] = int(self.p3_input.text)
            self.manager.current='result'
        except:
            self.error_label.text = "Не верно введены данные, попробуйте заново"

class Result(Screen):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        box = BoxLayout(orientation ="vertical", padding = 10, spacing = 10)
        self.info =Label(text= "")
        box.add_widget(self.info)

        btn = Button(text="Повторить")
        btn.on_press = self.again
        box.add_widget(btn)

        self.add_widget(box)

    def on_enter(self, *args):
        # вызывается автоматически при переходе на этот экран
        index = rufie(data['p1'], data['p2'], data['p3'])
        self.info.text = (f"{data['name']}, ваш индекс Руфье: {index:.2f}\n\n"
        f"{result(index)}")
        
    def again(self):
        start_screen = self.manager.get_screen('start')
        start_screen.error_label.text=""
        start_screen.name_input.text=""
        start_screen.age_input.text=""
        start_screen.p1_input.text=""
        practice_screen=self.manager.get_screen("practice")
        practice_screen.error_label.text=""
        practice_screen.p2_input.text=""
        practice_screen.p3_input.text=""
        self.manager.current='start'

class MainApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Start(name ='start'))
        sm.add_widget(Practice(name ='practice'))
        sm.add_widget(Result(name ='result'))
        return sm

MainApp().run()
