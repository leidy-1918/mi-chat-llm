import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from app.llm_client import consultar_modelo


class ChatUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Chat Local con LLM - Ollama")
        self.root.geometry("750x550")

        self.modelo = tk.StringVar(value="gemma2:2b")

        self.crear_interfaz()

    def crear_interfaz(self):

        # ====== FRAME SUPERIOR ======
        frame_top = ttk.Frame(self.root, padding=10)
        frame_top.pack(fill="x")

        ttk.Label(frame_top, text="Modelo:").pack(side="left", padx=5)

        self.combo = ttk.Combobox(
            frame_top,
            textvariable=self.modelo,
            values=["gemma2:2b", "llama3.2:3b", "llama3.1:8b"],
            state="readonly",
            width=20
        )
        self.combo.pack(side="left", padx=5)

        self.label_tiempo = ttk.Label(frame_top, text="Tiempo: -- seg")
        self.label_tiempo.pack(side="right", padx=10)

        # ====== AREA DE CHAT ======
        frame_chat = ttk.Frame(self.root, padding=10)
        frame_chat.pack(fill="both", expand=True)

        self.chat = scrolledtext.ScrolledText(
            frame_chat,
            wrap=tk.WORD,
            font=("Arial", 11)
        )
        self.chat.pack(fill="both", expand=True)

        # ====== FRAME INFERIOR ======
        frame_bottom = ttk.Frame(self.root, padding=10)
        frame_bottom.pack(fill="x")

        self.entrada = ttk.Entry(frame_bottom, font=("Arial", 11))
        self.entrada.pack(side="left", fill="x", expand=True, padx=5)

        btn_enviar = ttk.Button(frame_bottom, text="Enviar", command=self.enviar)
        btn_enviar.pack(side="left", padx=5)

        btn_limpiar = ttk.Button(frame_bottom, text="Limpiar chat", command=self.limpiar)
        btn_limpiar.pack(side="left", padx=5)

    # ===== FUNCIONES =====

    def enviar(self):

        prompt = self.entrada.get().strip()

        if not prompt:
            return

        modelo = self.modelo.get()

        self.chat.insert(tk.END, f"Tú: {prompt}\n\n")
        self.entrada.delete(0, tk.END)

        try:
            respuesta, tiempo = consultar_modelo(prompt, modelo)

            self.chat.insert(tk.END, f"LLM ({modelo}): {respuesta}\n\n")
            self.label_tiempo.config(text=f"Tiempo: {tiempo} seg")

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar con Ollama\n\n{e}")

    def limpiar(self):
        self.chat.delete("1.0", tk.END)


def iniciar_interfaz():
    root = tk.Tk()
    app = ChatUI(root)
    root.mainloop()