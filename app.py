from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from threading import Thread

from speech.recognizer import listen
from speech.speaker import speak
from commands.handler import handle_command


class VoiceApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        self.status = Label(
            text="🟢 Idle - Tap to start",
            font_size=24
        )

        self.button = Button(
            text="🎤 START ASSISTANT",
            font_size=32,
            size_hint=(1, 0.5),
            background_color=(0.2, 0.6, 1, 1)
        )

        self.button.bind(on_press=self.start_assistant)

        self.layout.add_widget(self.status)
        self.layout.add_widget(self.button)

        return self.layout

    def start_assistant(self, instance):
        self.update_status("🔵 Listening...")
        Thread(target=self.run_assistant, daemon=True).start()

    def update_status(self, text):
        Clock.schedule_once(lambda dt: setattr(self.status, 'text', text))

    def run_assistant(self):
        speak("Assistant activated")

        while True:
            command = listen()

            if not command:
                continue

            print("You said:", command)

            self.update_status("🟡 Processing...")

            response = handle_command(command)

            if response == "exit":
                speak("Goodbye")
                self.update_status("🔴 Stopped")
                break

            speak(response)
            self.update_status("🔵 Listening...")


if __name__ == "__main__":
    VoiceApp().run()