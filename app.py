"""
Aplicación principal - Sistema de Reconocimiento Facial con Detección de Emociones
Interfaz gráfica usando Tkinter con ttk
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import matplotlib
matplotlib.use('TkAgg')  # Backend para Tkinter
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from database import DatabaseManager
from face_module import FaceRecognitionModule
import threading

class FacialEmotionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 Sistema de Reconocimiento Facial con Detección de Emociones")
        self.root.geometry("900x700")
        self.root.resizable(False, False)
        
        # Configurar colores modernos
        self.colors = {
            'primary': '#2E86AB',      # Azul moderno
            'secondary': '#A23B72',    # Púrpura
            'success': '#4CAF50',      # Verde
            'warning': '#FF9800',      # Naranja
            'danger': '#F44336',       # Rojo
            'dark': '#212121',         # Oscuro
            'light': '#F5F5F5'         # Claro
        }
        
        # Configurar estilo
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configurar estilos personalizados
        self.setup_styles()
        
        # Inicializar módulos
        self.db = DatabaseManager()
        self.face_module = FaceRecognitionModule()
        
        # Ventana de registro inicial
        self.mostrar_ventana_registro()
    
    def setup_styles(self):
        """Configura estilos modernos para los widgets"""
        # Botones modernos
        self.style.configure('Modern.TButton',
                           background=self.colors['primary'],
                           foreground='white',
                           borderwidth=0,
                           focuscolor='none',
                           font=('Arial', 11, 'bold'))
        
        self.style.map('Modern.TButton',
                      background=[('active', '#1E5F8E')])
        
        # Botón secundario
        self.style.configure('Secondary.TButton',
                           background=self.colors['secondary'],
                           foreground='white',
                           borderwidth=0,
                           focuscolor='none',
                           font=('Arial', 11, 'bold'))
        
        self.style.map('Secondary.TButton',
                      background=[('active', '#8A2B62')])
        
        # Botón de éxito
        self.style.configure('Success.TButton',
                           background=self.colors['success'],
                           foreground='white',
                           borderwidth=0,
                           focuscolor='none',
                           font=('Arial', 11, 'bold'))
        
        self.style.map('Success.TButton',
                      background=[('active', '#45A049')])
        
        # Labels
        self.style.configure('Title.TLabel',
                           font=('Arial', 16, 'bold'),
                           foreground=self.colors['dark'])
        
        self.style.configure('Subtitle.TLabel',
                           font=('Arial', 12),
                           foreground=self.colors['dark'])
    
    def limpiar_ventana(self):
        """Limpia todos los widgets de la ventana actual"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def mostrar_ventana_registro(self):
        """Muestra la ventana de registro de personas"""
        self.limpiar_ventana()
        
        # Frame principal con fondo moderno
        main_frame = tk.Frame(self.root, bg=self.colors['light'])
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['primary'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="👤 REGISTRO DE PERSONA", 
                             font=('Arial', 18, 'bold'), fg='white', bg=self.colors['primary'])
        title_label.pack(pady=20)
        
        # Contenido
        content_frame = tk.Frame(main_frame, bg=self.colors['light'])
        content_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)
        
        # Formulario
        form_frame = tk.Frame(content_frame, bg='white', relief=tk.RAISED, borderwidth=2)
        form_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Campos del formulario
        fields_frame = tk.Frame(form_frame, bg='white')
        fields_frame.pack(pady=30)
        
        # Nombre
        tk.Label(fields_frame, text="📝 Nombre:", font=('Arial', 12, 'bold'), 
                bg='white', fg=self.colors['dark']).grid(row=0, column=0, sticky=tk.W, pady=10)
        self.nombre_entry = ttk.Entry(fields_frame, width=30, font=('Arial', 11))
        self.nombre_entry.grid(row=0, column=1, pady=10, padx=(20, 0))
        
        # Apellido
        tk.Label(fields_frame, text="📝 Apellido:", font=('Arial', 12, 'bold'), 
                bg='white', fg=self.colors['dark']).grid(row=1, column=0, sticky=tk.W, pady=10)
        self.apellido_entry = ttk.Entry(fields_frame, width=30, font=('Arial', 11))
        self.apellido_entry.grid(row=1, column=1, pady=10, padx=(20, 0))
        
        # Email
        tk.Label(fields_frame, text="📧 Email:", font=('Arial', 12, 'bold'), 
                bg='white', fg=self.colors['dark']).grid(row=2, column=0, sticky=tk.W, pady=10)
        self.email_entry = ttk.Entry(fields_frame, width=30, font=('Arial', 11))
        self.email_entry.grid(row=2, column=1, pady=10, padx=(20, 0))
        
        # Botones
        buttons_frame = tk.Frame(form_frame, bg='white')
        buttons_frame.pack(pady=20)
        
        registrar_btn = ttk.Button(buttons_frame, text="✅ Registrar Persona", 
                                  command=self.registrar_persona, style='Success.TButton', width=20)
        registrar_btn.pack(side=tk.LEFT, padx=10)
        
        menu_btn = ttk.Button(buttons_frame, text="🏠 Ir al Menú Principal", 
                             command=self.mostrar_menu_principal, style='Modern.TButton', width=20)
        menu_btn.pack(side=tk.LEFT, padx=10)
        
        # Footer
        footer_frame = tk.Frame(main_frame, bg=self.colors['dark'], height=40)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        footer_label = tk.Label(footer_frame, text="🤖 IA Facial Recognition System v1.0", 
                               font=('Arial', 10), fg='white', bg=self.colors['dark'])
        footer_label.pack(pady=10)
        
        # Enfocar primer campo
        self.nombre_entry.focus()
    
    def registrar_persona(self):
        """Registra una nueva persona en la base de datos"""
        nombre = self.nombre_entry.get().strip()
        apellido = self.apellido_entry.get().strip()
        email = self.email_entry.get().strip()
        
        # Validar campos
        if not nombre or not apellido or not email:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        # Registrar en base de datos
        persona_id = self.db.registrar_persona(nombre, apellido, email)
        
        if persona_id:
            messagebox.showinfo("Éxito", f"Persona {nombre} {apellido} registrada correctamente")
            
            # Limpiar campos
            self.nombre_entry.delete(0, tk.END)
            self.apellido_entry.delete(0, tk.END)
            self.email_entry.delete(0, tk.END)
            
            # Enfocar primer campo
            self.nombre_entry.focus()
        else:
            messagebox.showerror("Error", "No se pudo registrar la persona. El email ya existe o hubo un error.")
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal con las opciones principales"""
        self.limpiar_ventana()
        
        # Frame principal con fondo moderno
        main_frame = tk.Frame(self.root, bg=self.colors['light'])
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['primary'], height=100)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🎭 MENÚ PRINCIPAL", 
                             font=('Arial', 20, 'bold'), fg='white', bg=self.colors['primary'])
        title_label.pack(pady=15)
        
        subtitle_label = tk.Label(header_frame, text="Sistema de Reconocimiento Facial con Detección de Emociones", 
                                 font=('Arial', 12), fg='#B3E5FC', bg=self.colors['primary'])
        subtitle_label.pack()
        
        # Contenido principal sin scroll por ahora
        content_frame = tk.Frame(main_frame, bg=self.colors['light'])
        content_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)
        
        # Tarjetas de opciones
        cards_frame = tk.Frame(content_frame, bg=self.colors['light'])
        cards_frame.pack(expand=True)
        
        # Tarjeta 1: Capturar Rostro
        card1 = self.create_modern_card(cards_frame, "📸", "Capturar Rostro", 
                                       "Toma fotografías de rostros para el reconocimiento facial",
                                       self.mostrar_captura_rostro, self.colors['primary'])
        card1.grid(row=0, column=0, padx=40, pady=35)
        
        # Tarjeta 2: Detectar Emociones
        card2 = self.create_modern_card(cards_frame, "🎭", "Detectar Emociones", 
                                       "Análisis en tiempo real de expresiones faciales",
                                       self.iniciar_deteccion_emociones, self.colors['secondary'])
        card2.grid(row=0, column=1, padx=40, pady=35)
        
        # Tarjeta 3: Generar Reporte
        card3 = self.create_modern_card(cards_frame, "📊", "Generar Reporte", 
                                       "Visualiza estadísticas y historial de emociones",
                                       self.mostrar_reporte, self.colors['success'])
        card3.grid(row=1, column=0, padx=40, pady=35)
        
        # Tarjeta 4: Registrar Persona
        card4 = self.create_modern_card(cards_frame, "👤", "Registrar Nueva Persona", 
                                       "Agrega nuevas personas al sistema",
                                       self.mostrar_ventana_registro, self.colors['warning'])
        card4.grid(row=1, column=1, padx=40, pady=35)
        
        # Footer
        footer_frame = tk.Frame(main_frame, bg=self.colors['dark'], height=40)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        footer_label = tk.Label(footer_frame, text="🤖 IA Facial Recognition System v1.0 | Powered by DeepFace & OpenCV", 
                               font=('Arial', 10), fg='white', bg=self.colors['dark'])
        footer_label.pack(pady=10)
    
    def create_modern_card(self, parent, emoji, title, description, command, color):
        """Crea una tarjeta moderna con botón"""
        card = tk.Frame(parent, bg='white', relief=tk.RAISED, borderwidth=2, width=320, height=240)
        card.pack_propagate(False)
        
        # Hacer la tarjeta cliqueable
        def on_card_click(event):
            command()
        
        # Bind click events a toda la tarjeta
        card.bind("<Button-1>", on_card_click)
        
        # Emoji y título
        emoji_label = tk.Label(card, text=emoji, font=('Arial', 32), bg='white')
        emoji_label.pack(pady=(25, 10))
        
        title_label = tk.Label(card, text=title, font=('Arial', 18, 'bold'), 
                             bg='white', fg=self.colors['dark'])
        title_label.pack(pady=10)
        
        # Descripción
        desc_label = tk.Label(card, text=description, font=('Arial', 12), 
                            bg='white', fg='#666666', wraplength=280, justify=tk.CENTER)
        desc_label.pack(pady=10)
        
        # Botón
        btn = tk.Button(card, text="Abrir →", command=command, bg=color, fg='white',
                       font=('Arial', 13, 'bold'), relief=tk.FLAT, cursor='hand2',
                       activebackground=self.darken_color(color), width=14, height=2)
        btn.pack(pady=20)
        
        # Bind click events también a los widgets internos
        for widget in [emoji_label, title_label, desc_label]:
            widget.bind("<Button-1>", on_card_click)
        
        # Efecto hover
        def on_enter(event):
            card.config(relief=tk.RAISED, borderwidth=3)
        
        def on_leave(event):
            card.config(relief=tk.RAISED, borderwidth=2)
        
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
        
        return card
    
    def darken_color(self, color):
        """Oscurece un color para el estado activo"""
        # Simple implementación para oscurecer colores
        color_map = {
            '#2E86AB': '#1E5F8E',
            '#A23B72': '#8A2B62',
            '#4CAF50': '#45A049',
            '#FF9800': '#E68900'
        }
        return color_map.get(color, color)
    
    def mostrar_captura_rostro(self):
        """Muestra la ventana para capturar rostros"""
        personas = self.db.obtener_personas()
        
        if not personas:
            messagebox.showwarning("Advertencia", "No hay personas registradas. Registre una persona primero.")
            return
        
        # Crear ventana de selección
        seleccion_window = tk.Toplevel(self.root)
        seleccion_window.title("Seleccionar Persona")
        seleccion_window.geometry("400x300")
        seleccion_window.resizable(False, False)
        
        # Frame
        frame = ttk.Frame(seleccion_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Seleccione una persona:", 
                 font=('Arial', 12)).pack(pady=(0, 10))
        
        # Lista de personas
        listbox = tk.Listbox(frame, height=8, font=('Arial', 10))
        listbox.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        for persona in personas:
            persona_texto = f"{persona[1]} {persona[2]} - {persona[3]}"
            listbox.insert(tk.END, persona_texto)
        
        def capturar_seleccionado():
            seleccion = listbox.curselection()
            if not seleccion:
                messagebox.showwarning("Advertencia", "Seleccione una persona")
                return
            
            persona_index = seleccion[0]
            persona = personas[persona_index]
            persona_nombre = f"{persona[1]}_{persona[2]}"
            
            seleccion_window.destroy()
            
            # Iniciar captura en un hilo separado
            def capturar():
                try:
                    exito = self.face_module.capturar_rostros(persona_nombre)
                    
                    # Mostrar resultado en el hilo principal
                    self.root.after(0, lambda: self.mostrar_resultado_captura(exito))
                except Exception as e:
                    self.root.after(0, lambda: messagebox.showerror("Error", f"Error en la captura: {e}"))
            
            threading.Thread(target=capturar, daemon=True).start()
        
        # Botón de capturar
        capturar_btn = ttk.Button(frame, text="Capturar Rostro", 
                                 command=capturar_seleccionado, width=20)
        capturar_btn.pack(pady=10)
    
    def mostrar_resultado_captura(self, exito):
        """Muestra el resultado de la captura de rostros"""
        if exito:
            messagebox.showinfo("Éxito", "Capturas guardadas correctamente\n\nLas imágenes se han guardado en la carpeta 'dataset'")
        else:
            messagebox.showerror("Error", "No se pudieron capturar los rostros\n\nVerifique que:\n- La cámara esté conectada y funcionando\n- No haya otras aplicaciones usando la cámara\n- Tenga buena iluminación")
    
    def iniciar_deteccion_emociones(self):
        """Inicia la detección de emociones en tiempo real"""
        # Verificar que hay personas registradas
        personas = self.db.obtener_personas()
        if not personas:
            messagebox.showwarning("Advertencia", "No hay personas registradas. Registre una persona primero.")
            return
        
        # Verificar que hay rostros capturados
        import os
        if not os.path.exists('dataset'):
            messagebox.showwarning("Advertencia", "No existe la carpeta dataset. Primero capture rostros.")
            return
        
        # Verificar que hay carpetas de personas (no de emociones)
        emociones_carpetas = {'angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise'}
        carpetas_personas = []
        
        for item in os.listdir('dataset'):
            item_path = os.path.join('dataset', item)
            if os.path.isdir(item_path) and item not in emociones_carpetas:
                carpetas_personas.append(item)
        
        if not carpetas_personas:
            messagebox.showwarning("Advertencia", "No hay rostros capturados. Primero capture rostros de las personas registradas.")
            return
        
        # Función callback para guardar emociones
        def callback_emocion(persona, emocion, confianza):
            # Buscar ID de la persona
            personas_db = self.db.obtener_personas()
            persona_id = None
            
            for p in personas_db:
                if f"{p[1]}_{p[2]}" == persona:
                    persona_id = p[0]
                    break
            
            if persona_id:
                self.db.guardar_emocion(persona_id, emocion, confianza)
        
        # Mostrar instrucciones más detalladas
        messagebox.showinfo("Detección de Emociones", 
                           "La detección de emociones va a comenzar.\n\n"
                           "INSTRUCCIONES:\n"
                           "• Asegúrese de tener buena iluminación\n"
                           "• Mire directamente hacia la cámara\n"
                           "• La ventana de la cámara se abrirá automáticamente\n"
                           "• Presione 'q' en la ventana de la cámara para detener\n\n"
                           "Las emociones se guardarán automáticamente en la base de datos.")
        
        # Iniciar detección en un hilo separado
        def detectar():
            try:
                self.face_module.deteccion_emociones_tiempo_real(callback_emocion)
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Error en la detección: {e}"))
        
        threading.Thread(target=detectar, daemon=True).start()
    
    def mostrar_reporte(self):
        """Muestra la ventana de reportes"""
        personas = self.db.obtener_personas()
        
        if not personas:
            messagebox.showwarning("Advertencia", "No hay personas registradas. Registre una persona primero.")
            return
        
        # Crear ventana de selección
        seleccion_window = tk.Toplevel(self.root)
        seleccion_window.title("Generar Reporte")
        seleccion_window.geometry("500x400")
        seleccion_window.resizable(False, False)
        
        # Frame
        frame = ttk.Frame(seleccion_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Seleccione una persona:", 
                 font=('Arial', 12)).pack(pady=(0, 10))
        
        # Lista de personas
        listbox = tk.Listbox(frame, height=6, font=('Arial', 10))
        listbox.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        for persona in personas:
            persona_texto = f"{persona[1]} {persona[2]} - {persona[3]}"
            listbox.insert(tk.END, persona_texto)
        
        def generar_reporte_seleccionado():
            seleccion = listbox.curselection()
            if not seleccion:
                messagebox.showwarning("Advertencia", "Seleccione una persona")
                return
            
            persona_index = seleccion[0]
            persona = personas[persona_index]
            persona_id = persona[0]
            persona_nombre = f"{persona[1]} {persona[2]}"
            
            seleccion_window.destroy()
            self.mostrar_reporte_persona(persona_id, persona_nombre)
        
        # Botón de generar reporte
        reporte_btn = ttk.Button(frame, text="Generar Reporte", 
                                command=generar_reporte_seleccionado, width=20)
        reporte_btn.pack(pady=10)
    
    def mostrar_reporte_persona(self, persona_id, persona_nombre):
        """Muestra el reporte detallado de una persona"""
        # Crear ventana de reporte
        reporte_window = tk.Toplevel(self.root)
        reporte_window.title(f"Reporte - {persona_nombre}")
        reporte_window.geometry("800x600")
        
        # Frame principal
        main_frame = ttk.Frame(reporte_window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title_label = ttk.Label(main_frame, text=f"Reporte de Emociones - {persona_nombre}", 
                                font=('Arial', 14, 'bold'))
        title_label.pack(pady=(0, 20))
        
        # Notebook para pestañas
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña 1: Historial
        historial_frame = ttk.Frame(notebook)
        notebook.add(historial_frame, text="Historial")
        
        # Obtener historial
        historial = self.db.obtener_historial_emociones(persona_id)
        
        if historial:
            # Crear Treeview para el historial
            columns = ('Emoción', 'Confianza', 'Fecha', 'Hora')
            tree = ttk.Treeview(historial_frame, columns=columns, show='headings', height=15)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=150)
            
            # Agregar datos
            for registro in historial:
                emocion, confianza, fecha, hora = registro
                tree.insert('', tk.END, values=(emocion, f"{confianza:.1%}", fecha, hora))
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(historial_frame, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        else:
            ttk.Label(historial_frame, text="No hay registros de emociones para esta persona", 
                     font=('Arial', 11)).pack(pady=50)
        
        # Pestaña 2: Gráfico
        grafico_frame = ttk.Frame(notebook)
        notebook.add(grafico_frame, text="Gráfico")
        
        # Obtener estadísticas
        estadisticas = self.db.obtener_estadisticas_emociones(persona_id)
        
        if estadisticas:
            # Crear gráfico
            fig, ax = plt.subplots(figsize=(8, 6))
            
            emociones = [stat[0] for stat in estadisticas]
            counts = [stat[1] for stat in estadisticas]
            
            colors = plt.cm.Set3(range(len(emociones)))
            bars = ax.bar(emociones, counts, color=colors)
            
            ax.set_title('Distribución de Emociones Detectadas', fontsize=14, fontweight='bold')
            ax.set_xlabel('Emociones', fontsize=12)
            ax.set_ylabel('Frecuencia', fontsize=12)
            
            # Agregar etiquetas en las barras
            for bar, count in zip(bars, counts):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{count}', ha='center', va='bottom')
            
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            # Integrar gráfico en Tkinter
            canvas = FigureCanvasTkAgg(fig, grafico_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        else:
            ttk.Label(grafico_frame, text="No hay datos suficientes para generar el gráfico", 
                     font=('Arial', 11)).pack(pady=50)

def main():
    """Función principal de la aplicación"""
    root = tk.Tk()
    app = FacialEmotionApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
