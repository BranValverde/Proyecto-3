import tkinter as tk
from tkinter import messagebox
import os
RUTA_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_FONDO = os.path.join(RUTA_BASE, "imagenes", "fondo_inicio.png")


# =========================================================================

# VENTANA PRINCIPAL

# =========================================================================

class VentanaPrincipal(tk.Tk):
    
    def __init__(self):
        super().__init__()
        
        self.title("FIFA WORLD CUP 2026")
        self.state('zoomed')  
        
        # --- PALETA DE COLORES ---
        self.color_fondo = "#C5CCDB"     
        self.color_menu = "#111827"         
        self.color_menu_borde = "#374151"     
        self.color_boton_activo = "#111E6C"   
        self.color_boton_hover = "#111E6C"    
        self.color_boton_normal = "#1E293B"    
        self.color_dorado = "#FACC15"          
        self.color_texto_claro = "#FFFFFF"     
        self.color_texto_oscuro = "#0F172A"    
        self.color_texto_gris = "#64748B"      
        self.color_verde = "#16A34A"       
        
        self.configure(bg=self.color_fondo)
        

        self.hay_cambios = False 
        self.pantalla_actual = None
        
        self.mostrar_bienvenida()

# =========================================================================

# PANTALLA BIENVENIDA

# =========================================================================

    def mostrar_bienvenida(self):
        
        # Por si ya hay una pantalla abierta
        if self.pantalla_actual:
            self.pantalla_actual.destroy()
            

        self.pantalla_actual = tk.Frame(self, bg=self.color_menu)
        self.pantalla_actual.pack(fill=tk.BOTH, expand=True)
        
        # Imagen de fondo
        self.fondo_inicio = tk.PhotoImage(file=RUTA_FONDO)

        label_fondo = tk.Label(
            self.pantalla_actual,
            image=self.fondo_inicio
        )

        label_fondo.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1
        )

        
        # Botón COMENZAR
        tk.Button(self.pantalla_actual, text="COMENZAR", 
                  font=("Segoe UI", 16, "bold"), bg=self.color_boton_activo, 
                  fg=self.color_texto_claro, relief=tk.FLAT, cursor="hand2", 
                  padx=70, pady=16, command=self.mostrar_menu).place(relx=0.40, rely=0.73, anchor="center")
        
        
        # Botón SALIR 
        tk.Button(self.pantalla_actual, text="SALIR", 
                  font=("Segoe UI", 16, "bold"), bg=self.color_dorado, 
                  fg=self.color_texto_oscuro, relief=tk.FLAT, cursor="hand2", 
                  padx=70, pady=16, command=self.confirmar_salir).place(relx=0.60, rely=0.73, anchor="center")


    # =========================================================================
    
    #  MENÚ PRINCIPAL
    
    # =========================================================================
    
    def mostrar_menu(self):
        if self.pantalla_actual:
            self.pantalla_actual.destroy()
            
        # Contenedor
        contenedor = tk.Frame(self, bg=self.color_fondo)
        contenedor.pack(fill=tk.BOTH, expand=True)
        self.pantalla_actual = contenedor
        
        # Menu lateral 
        menu = tk.Frame(contenedor, bg=self.color_menu, width=290)
        menu.pack(side=tk.LEFT, fill=tk.Y)
        menu.pack_propagate(False)
        
        # Logo en el menu
        ruta_logo = os.path.join(RUTA_BASE, "imagenes", "logomenu.png")
        self.logo_menu = tk.PhotoImage(file=ruta_logo)
        self.logo_menu = self.logo_menu.subsample(10, 10)
        tk.Label(menu, image=self.logo_menu, bg=self.color_menu).pack(pady=(20, 15))
        
        tk.Frame(menu, bg=self.color_dorado, height=2).pack(fill=tk.X, padx=20, pady=(0, 15))
        
        # Botones del menú lateral
        self.crear_boton_menu(menu, "Inicio", self.cargar_inicio)
        self.crear_boton_menu(menu, "Países", self.cargar_paises)
        self.crear_boton_menu(menu, "Selecciones", self.cargar_selecciones)
        self.crear_boton_menu(menu, "Entrenadores", self.cargar_entrenadores)
        self.crear_boton_menu(menu, "Jugadores", self.cargar_jugadores)
        self.crear_boton_menu(menu, "Configurar Mundial", self.cargar_configurar)
        self.crear_boton_menu(menu, "Simular Mundial", self.cargar_simular)
        self.crear_boton_menu(menu, "Estadísticas", self.cargar_estadisticas)
        
        tk.Frame(menu, bg=self.color_menu, height=20).pack(fill=tk.X)
        
        # Botón volver
        tk.Button(menu, text="Volver al Inicio", font=("Segoe UI", 12, "bold"), 
                  bg=self.color_boton_normal, fg=self.color_texto_claro, 
                  relief=tk.FLAT, cursor="hand2", pady=10,
                  command=self.volver_inicio).pack(fill=tk.X, pady=10, padx=15)

        # Contenido
        self.area_contenido = tk.Frame(contenedor, bg=self.color_fondo)
        self.area_contenido.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.cargar_inicio()

    # =========================================================================
    
    # MÉTODOS AUXILIARES Y PANTALLAS
    
    # =========================================================================
    
    def crear_boton_menu(self, padre, texto, comando):
        
        boton = tk.Button(padre, text=texto, font=("Segoe UI", 13), 
                          bg=self.color_menu, fg=self.color_texto_claro, 
                          activebackground=self.color_boton_activo, 
                          activeforeground=self.color_texto_claro, 
                          relief=tk.FLAT, anchor="w", padx=30, pady=15, 
                          cursor="hand2", command=comando)
        boton.pack(fill=tk.X, pady=2, padx=10)
        
        # Efecto hover
        boton.bind("<Enter>",lambda e: boton.configure(bg=self.color_boton_hover, font=("Segoe UI",13,"bold")))
        boton.bind("<Leave>", lambda e: boton.configure(bg=self.color_menu, font=("Segoe UI",13)))

    def limpiar_contenido(self):
        
        for widget in self.area_contenido.winfo_children():
            widget.destroy()
        self.hay_cambios = False

    def cargar_inicio(self):
        self.limpiar_contenido()
        
        # Título grande
        tk.Label(self.area_contenido, text="Bienvenido al Mundial FIFA 2026", 
                 font=("Segoe UI", 30, "bold"), bg=self.color_fondo, 
                 fg=self.color_texto_oscuro).pack(pady=(40, 10))
        
        # Subtítulo
        tk.Label(self.area_contenido, text="Panel de administración del torneo", 
                 font=("Segoe UI", 13), bg=self.color_fondo, 
                 fg=self.color_texto_gris).pack(pady=(0, 40))
        
        # Contenedor 
        tarjetas = tk.Frame(self.area_contenido, bg=self.color_fondo)
        tarjetas.pack()
        
        # Las 4 tarjetas
        self.crear_tarjeta(tarjetas, "Países", "0", 0, 0)
        self.crear_tarjeta(tarjetas, "Selecciones", "0", 0, 1)
        self.crear_tarjeta(tarjetas, "Jugadores", "0", 1, 0)
        self.crear_tarjeta(tarjetas, "Entrenadores", "0", 1, 1)

    def crear_tarjeta(self, padre, titulo, numero, fila, columna):
        """Crea una tarjeta bonita para el dashboard."""
        tarjeta = tk.Frame(padre, bg=self.color_texto_claro, width=240, height=150,
                           relief="flat", bd=0, highlightthickness=1, highlightbackground="#E5E7EB")
        tarjeta.grid(row=fila, column=columna, padx=20, pady=20, sticky="nsew")
        tarjeta.grid_propagate(False)
        
        # Número grande
        tk.Label(tarjeta, text=numero, font=("Segoe UI", 40, "bold"), 
                 bg=self.color_texto_claro, fg=self.color_boton_activo).pack(pady=(25, 5))
        
        # Título
        tk.Label(tarjeta, text=titulo, font=("Segoe UI", 14), 
                 bg=self.color_texto_claro, fg=self.color_texto_oscuro).pack()

    # Botones de Funciones
    def cargar_paises(self): self.limpiar_contenido()
    def cargar_selecciones(self): self.limpiar_contenido()
    def cargar_entrenadores(self): self.limpiar_contenido()
    def cargar_jugadores(self): self.limpiar_contenido()
    def cargar_configurar(self): self.limpiar_contenido()
    def cargar_simular(self): self.limpiar_contenido()
    def cargar_estadisticas(self): self.limpiar_contenido()

    def volver_inicio(self):
        if self.hay_cambios:
            mensaje = "Hay cambios sin guardar. ¿Desea volver al inicio de todos modos?"
            if not messagebox.askyesno("Atención", mensaje):
                return
        self.mostrar_bienvenida()

    def confirmar_salir(self):
        if messagebox.askyesno("Salir", "¿Estás seguro de que deseas salir del sistema?"):
            self.destroy()

# =========================================================================

# EJECUCIÓN DEL PROGRAMA

# =========================================================================

if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()
