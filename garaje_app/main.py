import tkinter as tk
from ui.app_tkinter import GarajeApp
from servicios.garaje_servicio import GarajeServicio

def main():
    root = tk.Tk()
    # Instanciamos el servicio (lógica)
    servicio = GarajeServicio()
    # Pasamos el servicio a la UI (Inyección de dependencias básica)
    app = GarajeApp(root, servicio)
    
    root.mainloop()

if __name__ == "__main__":
    main()