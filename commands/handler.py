from vision.ocr_reader import read_text

def handle_command(command):
    if "hello" in command:
        return "Hello, how can I help you?"
    
    elif "your name" in command:
        return "I am your AI assistant"

    elif "read text" in command:
        return read_text()

    elif "exit" in command:
        return "exit"
    
    else:
        return "Sorry, I did not understand that"