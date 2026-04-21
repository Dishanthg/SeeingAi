from speech.recognizer import listen
from speech.speaker import speak
from commands.handler import handle_command

def main():
    speak("Assistant activated. Say something.")

    while True:
        command = listen()
        print("You said:", command)

        if not command:
            continue

        response = handle_command(command)

        if response == "exit":
            speak("Goodbye")
            break

        speak(response)

if __name__ == "__main__":
    main()
