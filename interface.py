import tkinter as tk
from main import MorphAnalyzer

analyzer = MorphAnalyzer()

def analyze_input_text():
    text = text_input.get("1.0", tk.END).strip()
    if not text:
        return
    results = analyzer.analyze_text(text)
    output.delete("1.0", tk.END)
    for res in results:
        output.insert(tk.END, f"{res['word']} -> {res['lemma']}, {res['part_of_speech']}, "
                              f"{res['gender']}, {res['number']}, {res['case']}, {res['tense']}\n")

def analyze_test_texts():
    output.delete("1.0", tk.END)
    test_results = analyzer.run_tests()
    for key, res_list in test_results.items():
        output.insert(tk.END, f"\n--- {key} ---\n")
        for res in res_list:
            output.insert(tk.END, f"{res['word']} -> {res['lemma']}, {res['part_of_speech']}, "
                                  f"{res['gender']}, {res['number']}, {res['case']}, {res['tense']}\n")

root = tk.Tk()
root.title("Морфологічний аналізатор")

text_input = tk.Text(root, height=10, width=60)
text_input.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack()

analyze_input_btn = tk.Button(btn_frame, text="Аналізувати введений текст", command=analyze_input_text)
analyze_input_btn.grid(row=0, column=0, padx=5, pady=5)

analyze_test_btn = tk.Button(btn_frame, text="Аналізувати тестові тексти", command=analyze_test_texts)
analyze_test_btn.grid(row=0, column=1, padx=5, pady=5)

output = tk.Text(root, height=20, width=80)
output.pack(pady=5)

root.mainloop()