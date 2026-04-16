import tkinter as tk

current_morse = ""
current_text = ""

morse_code_dictionary = {
    ".-": "A",
    "-...": "B",
    "-.-.": "C",
    "-..": "D",
    ".": "E",
    "..-.": "F",
    "--.": "G",
    "....": "H",
    "..": "I",
    ".---": "J",
    "-.-": "K",
    ".-..": "L",
    "--": "M",
    "-.": "N",
    "---": "O",
    ".--.": "P",
    "--.-": "Q",
    ".-.": "R",
    "...": "S",
    "-": "T",
    "..-": "U",
    "...-": "V",
    ".--": "W",
    "-..-": "X",
    "-.--": "Y",
    "--..": "Z",
}

print("Use . on the Keyboard to add a short signal!")
print("Use - on the Keyboard to add a long signal!")
print("Use Space on the Keyboard to finish a letter!")
print("Use Enter on the Keyboard to finish a word!")
print("Use Backspace on the Keyboard to remove a signal!")

def get_key(event):
    global current_morse
    global current_text

    if event.char == ".":
        current_morse += "."
        show_current_morse_label.config(text=current_morse)
    elif event.char == "-":
        current_morse += "-"
        show_current_morse_label.config(text=current_morse)
    elif event.keysym == "BackSpace":
        current_morse = current_morse[:-1]
        show_current_morse_label.config(text=current_morse)
    elif event.keysym == "space":
            if current_morse in morse_code_dictionary:
                current_text += morse_code_dictionary[current_morse]
                final_text_field.config(state="normal")
                final_text_field.delete("1.0", tk.END)
                final_text_field.insert(tk.END, current_text)
                final_text_field.config(state="disabled")
                current_morse = ""
                show_current_morse_label.config(text=current_morse)
            else:
                print("Es gibt nicht so ein Morsecode")
    elif event.keysym == "Return":
        if current_morse in morse_code_dictionary:
            current_text += morse_code_dictionary[current_morse]
            current_text += " "
            final_text_field.config(state="normal")
            final_text_field.delete("1.0", tk.END)
            final_text_field.insert(tk.END, current_text)
            final_text_field.config(state="disabled")
            current_morse = ""
            show_current_morse_label.config(text=current_morse)
        else:
            print("Es gibt nicht so ein Morsecode")

window = tk.Tk()
window.title("Morse Code Translator")
window.geometry("400x300")

current_morse_label = tk.Label(window, text="Current Morse:", font=("Arial", 16))
current_morse_label.pack(pady=10)

show_current_morse_label = tk.Label(window, text=current_morse, font=("Arial", 16))
show_current_morse_label.pack(pady=15)

current_text_label = tk.Label(window, text="Current Text", font=("Arial", 16))
current_text_label.pack(pady=30)

final_text_field = tk.Text(window, height=10, width=40)
final_text_field.pack(pady=30)

final_text_field.config(state="disabled")

window.bind("<Key>", get_key)


window.mainloop()