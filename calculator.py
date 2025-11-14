import speech_recognition as sr
import pyttsx3
import re

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def get_audio():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        speak("Please say your calculation")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""
    except sr.RequestError:
        speak("Sorry, the service is unavailable.")
        return ""

def calculate(command):
    try:
        command = command.replace("plus", "+")\
                         .replace("minus", "-")\
                         .replace("times", "*")\
                         .replace("multiplied by", "*")\
                         .replace("multiply", "*")\
                         .replace("x", "*")\
                         .replace("divided by", "/")\
                         .replace("divide", "/")

        expression = re.findall(r"[\d.]+|\+|\-|\*|\/", command)
        if len(expression) != 3:
            speak("Sorry, I couldn't understand the full expression.")
            return

        num1 = float(expression[0])
        op = expression[1]
        num2 = float(expression[2])

        result = None
        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                speak("Cannot divide by zero.")
                return
            result = num1 / num2
        else:
            speak("Unknown operation.")
            return

        speak(f"The result is {result}")
        print(f"Result: {result}")
    except Exception as e:
        print(f"Error: {e}")
        speak("Something went wrong.")

def main():
    while True:
        command = get_audio()
        if "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        if command:
            calculate(command)

if __name__ == "__main__":
    main()
