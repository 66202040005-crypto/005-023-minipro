from pyscript import document, when  # type: ignore
from js import window  # type: ignore

# --- 1. Class แม่ ---
class Fruit:
    def __init__(self, sound_text="", display_text=""):
        self.sound_text = sound_text
        self.display_text = display_text

    def speak(self):
        if self.sound_text:
            utterance = window.SpeechSynthesisUtterance.new(self.sound_text)
            utterance.lang = "en-US"
            window.speechSynthesis.speak(utterance)
        return self.display_text


# --- 2. Class ลูก ---
class Apple(Fruit):
    def __init__(self):
        super().__init__("Apple", "🍎 แอปเปิล")

class Banana(Fruit):
    def __init__(self):
        super().__init__("Banana", "🍌 กล้วย")

class Watermelon(Fruit):
    def __init__(self):
        super().__init__("Watermelon", "🍉 แตงโม")

class Orange(Fruit):
    def __init__(self):
        super().__init__("Orange", "🍊 ส้ม")

class Grape(Fruit):
    def __init__(self):
        super().__init__("Grape", "🍇 องุ่น")


# --- 3. Event ---
@when("click", "#btn_sound")
def play_sound(event):
    choice = document.getElementById("fruit_selector").value

    fruits = {
        "apple": Apple,
        "banana": Banana,
        "watermelon": Watermelon,
        "orange": Orange,
        "grape": Grape,
    }

    if choice in fruits:
        fruit = fruits[choice]()
        document.getElementById("output").innerText = fruit.speak()