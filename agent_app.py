import tkinter as tk
from tkinter import scrolledtext
import ollama
import threading

def ask_ollama():
    user_input = entry.get()
    if not user_input: return
    
    chat_history.insert(tk.END, f"Vous: {user_input}\n")
    entry.delete(0, tk.END)
    
    # Exécuter dans un thread pour ne pas freezer la fenêtre
    def run():
        try:
            response = ollama.chat(model='ds-agent', messages=[{'role': 'user', 'content': user_input}])
            reply = response['message']['content']
            chat_history.insert(tk.END, f"Agent: {reply}\n\n")
            chat_history.see(tk.END)
        except Exception as e:
            chat_history.insert(tk.END, f"Erreur: {str(e)}\n")

    threading.Thread(target=run).start()

# Interface Graphique
root = tk.Tk()
root.title("Mon Agent Local DS")
root.geometry("600x500")

chat_history = scrolledtext.ScrolledText(root, wrap=tk.WORD)
chat_history.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(padx=10, pady=10, fill=tk.X)
entry.bind("<Return>", lambda e: ask_ollama())

btn = tk.Button(root, text="Envoyer", command=ask_ollama, bg="blue", fg="white")
btn.pack(pady=5)

root.mainloop()