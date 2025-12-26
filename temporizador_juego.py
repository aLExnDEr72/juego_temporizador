import tkinter as tk
import sys

# Detectar si estamos en Windows
ES_WINDOWS = sys.platform.startswith("win")

if ES_WINDOWS:
    import winsound

TIEMPO_INICIAL = 5 * 60  # 5 minutos

class Equipo:
    def __init__(self, root, nombre, lado):
        self.root = root
        self.nombre = nombre
        self.tiempo = TIEMPO_INICIAL
        self.corriendo = False
        self.contador = 0
        self.terminado = False

        self.frame = tk.Frame(root, bg="#222", padx=40, pady=40)
        self.frame.pack(side=lado, expand=True, fill="both")

        self.titulo = tk.Label(
            self.frame,
            text=nombre,
            fg="white",
            bg="#222",
            font=("Arial", 28, "bold")
        )
        self.titulo.pack(pady=20)

        self.tiempo_label = tk.Label(
            self.frame,
            text=self.formato_tiempo(),
            fg="lime",
            bg="#222",
            font=("Arial", 96, "bold")
        )
        self.tiempo_label.pack(pady=40)

        self.boton_timer = tk.Button(
            self.frame,
            text="Iniciar / Pausar",
            font=("Arial", 18),
            command=self.toggle
        )
        self.boton_timer.pack(pady=20)

        self.contador_label = tk.Label(
            self.frame,
            text="Versículos: 0",
            fg="white",
            bg="#222",
            font=("Arial", 48, "bold")
        )
        self.contador_label.pack(pady=20)

        botones = tk.Frame(self.frame, bg="#222")
        botones.pack(pady=10)

        tk.Button(
            botones,
            text="+1",
            width=5,
            font=("Arial", 18),
            command=self.sumar
        ).pack(side=tk.LEFT, padx=10)

        tk.Button(
            botones,
            text="-1",
            width=5,
            font=("Arial", 18),
            command=self.restar
        ).pack(side=tk.LEFT, padx=10)

    def formato_tiempo(self):
        m = self.tiempo // 60
        s = self.tiempo % 60
        return f"{m:02}:{s:02}"

    def actualizar(self):
        if self.corriendo and self.tiempo > 0:
            self.tiempo -= 1
            self.tiempo_label.config(text=self.formato_tiempo())
            self.root.after(1000, self.actualizar)
        elif self.tiempo == 0 and not self.terminado:
            self.terminado = True
            self.corriendo = False
            self.tiempo_label.config(text="00:00", fg="red")
            self.alerta_sonido()

    def toggle(self):
        if not self.corriendo and self.tiempo > 0:
            self.root.detener_todos()
            self.corriendo = True
            self.actualizar()
        else:
            self.corriendo = False

    def detener(self):
        self.corriendo = False

    def reiniciar(self):
        self.detener()
        self.tiempo = TIEMPO_INICIAL
        self.terminado = False
        self.tiempo_label.config(
            text=self.formato_tiempo(),
            fg="lime"
        )

    def reiniciar_contador(self):
        self.contador = 0
        self.actualizar_contador()

    def sumar(self):
        self.contador += 1
        self.actualizar_contador()

    def restar(self):
        if self.contador > 0:
            self.contador -= 1
            self.actualizar_contador()

    def actualizar_contador(self):
        self.contador_label.config(
            text=f"Versículos: {self.contador}"
        )

    def alerta_sonido(self):
        if ES_WINDOWS:
            for _ in range(3):
                winsound.Beep(1000, 500)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Juego de Preguntas")
        self.attributes("-fullscreen", True)
        self.configure(bg="black")

        self.equipo_a = Equipo(self, "Equipo A", tk.LEFT)
        self.equipo_b = Equipo(self, "Equipo B", tk.RIGHT)

        barra = tk.Frame(self, bg="black")
        barra.pack(side=tk.BOTTOM, pady=30)

        tk.Button(
            barra,
            text="Reiniciar Temporizadores",
            font=("Arial", 22, "bold"),
            bg="red",
            fg="#444444",   # ← TEXTO GRIS OSCURO
            padx=20,
            pady=10,
            command=self.reiniciar_todo
        ).pack()

    def detener_todos(self):
        self.equipo_a.detener()
        self.equipo_b.detener()

    def reiniciar_todo(self):
        self.detener_todos()
        self.equipo_a.reiniciar()
        self.equipo_b.reiniciar()
        self.equipo_a.reiniciar_contador()
        self.equipo_b.reiniciar_contador()


if __name__ == "__main__":
    app = App()
    app.mainloop()
