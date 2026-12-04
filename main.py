
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Line
from kivy.metrics import dp
from kivy.core.window import Window

Window.clearcolor = (0.015, 0.025, 0.06, 1)

class Reactor(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas:
            Color(0.0, 0.7, 1, 0.15)
            Ellipse(pos=(0, 0), size=(dp(180), dp(180)))
            Color(0.0, 0.7, 1, 1)
            Line(circle=(dp(90), dp(90), dp(85)), width=2)
            Line(circle=(dp(90), dp(90), dp(65)), width=2)
            Color(0.2, 0.9, 1, 1)
            Ellipse(pos=(dp(65), dp(65)), size=(dp(50), dp(50)))

class JarvisApp(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(12)
        )

        title = Label(
            text="[b]J.A.R.V.I.S[/b]",
            markup=True,
            font_size="34sp",
            color=(0.1, 0.8, 1, 1),
            size_hint_y=0.12
        )
        root.add_widget(title)

        root.add_widget(Label(
            text="PERSONAL AI ASSISTANT",
            color=(0.5, 0.8, 1, 1),
            size_hint_y=0.06
        ))

        reactor = Reactor(size_hint_y=0.38)
        root.add_widget(reactor)

        self.status = Label(
            text="SYSTEM ONLINE",
            color=(0, 1, 0.8, 1),
            font_size="18sp",
            size_hint_y=0.1
        )
        root.add_widget(self.status)

        buttons = GridLayout(
            cols=2,
            spacing=dp(10),
            size_hint_y=0.25
        )

        commands = [
            "VOICE ASSISTANT",
            "AI BRAIN",
            "APP CONTROL",
            "SETTINGS"
        ]

        for command in commands:
            btn = Button(
                text=command,
                background_normal="",
                background_color=(0, 0.25, 0.5, 1),
                color=(0.4, 0.9, 1, 1)
            )
            btn.bind(
                on_press=lambda instance, name=command:
                self.action(name)
            )
            buttons.add_widget(btn)

        root.add_widget(buttons)

        root.add_widget(Label(
            text="OWNER MODE | JARVIS V1",
            color=(0.3, 0.6, 0.8, 1),
            size_hint_y=0.07
        ))

        return root

    def action(self, name):
        self.status.text = name + " SELECTED"
0

JarvisApp().run()


