import json
import time
import keyboard
import mouse

with open("settings.json", "r") as f:
    settings = json.load(f)

keyboard.press_and_release("alt+tab")
for i in settings['people']:
    mouse.move(settings['mouselocations']['learningactivites']
               ['x'], settings['mouselocations']['learningactivites']['y'])
    time.sleep(0.7)
    mouse.click()
    keyboard.write(settings['learningactivity'])
    keyboard.press_and_release("down")
    keyboard.press_and_release("enter")
    mouse.move(settings['mouselocations']['filtername']['x'],
               settings['mouselocations']['filtername']['y'])
    time.sleep(0.7)
    mouse.click()
    keyboard.write(i)
    keyboard.press_and_release("down")
    keyboard.press_and_release("enter")
    mouse.move(settings['mouselocations']['applyfilter']['x'],
               settings['mouselocations']['applyfilter']['y'])
    time.sleep(0.7)
    mouse.click()
    mouse.move(settings['mouselocations']['viewbutton']['x'],
               settings['mouselocations']['viewbutton']['y'])
    time.sleep(1.3)
    keyboard.press("ctrl")
    mouse.click()
    time.sleep(0.7)
    keyboard.press_and_release("ctrl+tab")
    input(f'enter when done with {i}')
    keyboard.press_and_release("alt+tab")
    time.sleep(0.7)
    keyboard.press_and_release("ctrl+w")
