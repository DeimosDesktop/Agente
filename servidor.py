############################################
## VISITA MIRPAS.COM PARA MÁS INFORMACIÓN ##
##     https://mirpas.com/Lenguajes/4/    ##
############################################

import socket
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext
import time
import queue

# Configuración de red
HOST = '127.0.0.1'
PORT = 65432

class AdminPanel:
    def __init__(self, root):
        self.root = root
        self.root.title("Panel de Administración Remota (Educativo)")
        self.root.geometry("500x600")
        
        self.client_socket = None
        self.conn_thread = None
        self.running = True
        self.respuesta_queue = queue.Queue()
        self.timeout = 5

        # Elementos de la interfaz
        self.status_label = tk.Label(root, text="Estado: Esperando conexión...", fg="orange", font=("Arial", 12))
        self.status_label.pack(pady=10)

        # Información del servidor
        self.info_label = tk.Label(root, text=f"Servidor: {HOST}:{PORT}", font=("Arial", 10), fg="gray")
        self.info_label.pack(pady=5)

        # Frame para los botones principales
        frame_buttons = tk.Frame(root)
        frame_buttons.pack(pady=10)

        # Botones de funciones administrativas
        self.btn_msg = tk.Button(frame_buttons, text="Enviar Alerta Visual", command=self.enviar_alerta, state=tk.DISABLED, width=20)
        self.btn_msg.grid(row=0, column=0, pady=5, padx=5)

        self.btn_shutdown = tk.Button(frame_buttons, text="Programar Apagado Seguro", command=self.apagar_remoto, state=tk.DISABLED, width=20)
        self.btn_shutdown.grid(row=0, column=1, pady=5, padx=5)

        self.btn_info = tk.Button(frame_buttons, text="Solicitar Info del Sistema", command=self.pedir_info, state=tk.DISABLED, width=20)
        self.btn_info.grid(row=1, column=0, pady=5, padx=5)

        # Nuevos botones para el keylogger
        self.btn_start_keylog = tk.Button(frame_buttons, text="Iniciar Keylogger", command=self.iniciar_keylogger, state=tk.DISABLED, width=20)
        self.btn_start_keylog.grid(row=1, column=1, pady=5, padx=5)

        self.btn_stop_keylog = tk.Button(frame_buttons, text="Detener Keylogger", command=self.detener_keylogger, state=tk.DISABLED, width=20)
        self.btn_stop_keylog.grid(row=2, column=0, pady=5, padx=5)

        self.btn_get_keylog = tk.Button(frame_buttons, text="Obtener Log de Teclas", command=self.obtener_keylog, state=tk.DISABLED, width=20)
        self.btn_get_keylog.grid(row=2, column=1, pady=5, padx=5)

        # Botón para probar conexión
        self.btn_ping = tk.Button(frame_buttons, text="Test Conexión", command=self.test_conexion, state=tk.DISABLED, width=20)
        self.btn_ping.grid(row=3, column=0, columnspan=2, pady=5, padx=5)

        # Área de texto para mostrar respuestas
        self.log_area = scrolledtext.ScrolledText(root, height=15, width=60, font=("Consolas", 10))
        self.log_area.pack(pady=10, padx=10)
        self.log_area.insert(tk.END, "=== Panel de Control Administrativo ===\n")
        self.log_area.insert(tk.END, f"Servidor iniciado en {HOST}:{PORT}\n")
        self.log_area.insert(tk.END, "Esperando conexión del agente...\n")
        self.log_area.insert(tk.END, "Asegúrate de que el cliente esté ejecutándose\n\n")

        # Iniciar el servidor en un hilo secundario
        self.start_server()
        
        # Iniciar el procesamiento de respuestas
        self.procesar_respuestas()

    def log_message(self, message):
        """Añade un mensaje al área de log"""
        timestamp = time.strftime("%H:%M:%S")
        self.log_area.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_area.see(tk.END)

    def start_server(self):
        """Inicia el servidor en un hilo separado"""
        def iniciar():
            try:
                self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                self.server_socket.bind((HOST, PORT))
                self.server_socket.listen(1)
                self.server_socket.settimeout(1.0)
                
                self.log_message(f"Servidor escuchando en {HOST}:{PORT}")
                
                while self.running:
                    try:
                        self.client_socket, addr = self.server_socket.accept()
                        self.client_socket.settimeout(5.0)
                        self.status_label.config(text=f"Conectado a: {addr[0]}", fg="green")
                        self.log_message(f"✅ Cliente conectado desde {addr[0]}:{addr[1]}")
                        self.root.after(0, self.activar_botones)
                        
                        # Iniciar hilo para recibir respuestas
                        threading.Thread(target=self.recibir_respuestas, daemon=True).start()
                        break
                    except socket.timeout:
                        continue
                    except Exception as e:
                        self.log_message(f"Error en accept: {e}")
                        break
                        
            except Exception as e:
                self.status_label.config(text="Error en el servidor", fg="red")
                self.log_message(f"❌ Error iniciando servidor: {e}")
                self.log_message("Posibles soluciones:")
                self.log_message("  1. Asegúrate de que el puerto 65432 esté libre")
                self.log_message("  2. Ejecuta como administrador si es necesario")
        
        self.conn_thread = threading.Thread(target=iniciar, daemon=True)
        self.conn_thread.start()

    def recibir_respuestas(self):
        """Hilo que recibe respuestas del cliente"""
        while self.running and self.client_socket:
            try:
                respuesta = self.client_socket.recv(4096).decode('utf-8')
                if respuesta:
                    self.respuesta_queue.put(respuesta)
                else:
                    self.log_message("⚠️ Cliente cerró la conexión")
                    self.root.after(0, self.desactivar_botones)
                    break
            except socket.timeout:
                continue
            except ConnectionResetError:
                self.log_message("⚠️ Conexión reseteada por el cliente")
                self.root.after(0, self.desactivar_botones)
                break
            except Exception as e:
                self.log_message(f"Error recibiendo: {e}")
                break

    def procesar_respuestas(self):
        """Procesa las respuestas en la cola"""
        try:
            while not self.respuesta_queue.empty():
                respuesta = self.respuesta_queue.get_nowait()
                self.procesar_respuesta(respuesta)
        except:
            pass
        finally:
            self.root.after(100, self.procesar_respuestas)

    def procesar_respuesta(self, respuesta):
        """Procesa una respuesta del cliente"""
        self.log_message(f"📨 Respuesta: {respuesta[:50]}...")
        
        if ":" in respuesta:
            tipo, contenido = respuesta.split(":", 1)
            
            if tipo == "KEYLOG_RESPONSE":
                self.mostrar_informacion("📝 Registro de Teclas", contenido)
            elif tipo == "SYSINFO_RESPONSE":
                self.mostrar_informacion("💻 Información del Sistema", contenido)
            elif tipo == "PING_RESPONSE":
                self.log_message(f"✅ {contenido}")
                messagebox.showinfo("✅ Test Conexión", f"¡Conexión exitosa!\n\n{contenido}")
            else:
                self.log_message(f"Respuesta: {respuesta}")
        else:
            self.log_message(f"Respuesta: {respuesta}")

    def activar_botones(self):
        """Activa todos los botones cuando hay conexión"""
        self.btn_msg.config(state=tk.NORMAL)
        self.btn_shutdown.config(state=tk.NORMAL)
        self.btn_info.config(state=tk.NORMAL)
        self.btn_start_keylog.config(state=tk.NORMAL)
        self.btn_stop_keylog.config(state=tk.NORMAL)
        self.btn_get_keylog.config(state=tk.NORMAL)
        self.btn_ping.config(state=tk.NORMAL)
        self.status_label.config(text="✅ Conectado", fg="green")

    def desactivar_botones(self):
        """Desactiva todos los botones cuando se pierde la conexión"""
        self.btn_msg.config(state=tk.DISABLED)
        self.btn_shutdown.config(state=tk.DISABLED)
        self.btn_info.config(state=tk.DISABLED)
        self.btn_start_keylog.config(state=tk.DISABLED)
        self.btn_stop_keylog.config(state=tk.DISABLED)
        self.btn_get_keylog.config(state=tk.DISABLED)
        self.btn_ping.config(state=tk.DISABLED)
        self.status_label.config(text="❌ Conexión perdida", fg="red")

    def enviar_comando_sin_esperar(self, comando):
        """Envía un comando sin esperar respuesta"""
        if not self.client_socket:
            messagebox.showerror("Error", "No hay conexión con el cliente")
            return False
            
        try:
            self.client_socket.sendall(comando.encode('utf-8'))
            self.log_message(f"📤 Comando enviado: {comando}")
            return True
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo enviar: {e}")
            self.log_message(f"Error: {e}")
            self.desactivar_botones()
            return False

    def enviar_comando_con_respuesta(self, comando):
        """Envía un comando y espera respuesta"""
        if not self.client_socket:
            messagebox.showerror("Error", "No hay conexión con el cliente")
            return
            
        try:
            self.client_socket.sendall(comando.encode('utf-8'))
            self.log_message(f"📤 Comando enviado: {comando}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo enviar: {e}")
            self.log_message(f"Error: {e}")

    def mostrar_informacion(self, titulo, contenido):
        """Muestra información en una ventana separada"""
        ventana_info = tk.Toplevel(self.root)
        ventana_info.title(titulo)
        ventana_info.geometry("600x400")
        
        text_area = scrolledtext.ScrolledText(ventana_info, wrap=tk.WORD, font=("Consolas", 10))
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_area.insert(tk.END, contenido)
        text_area.config(state=tk.DISABLED)

    # Funciones de los botones
    def enviar_alerta(self):
        if self.enviar_comando_sin_esperar("ALERTA"):
            messagebox.showinfo("✅ Comando Enviado", "Alerta enviada al cliente")

    def apagar_remoto(self):
        if messagebox.askyesno("⚠️ Confirmar", "¿Estás seguro de querer apagar el sistema remoto?"):
            if self.enviar_comando_sin_esperar("SHUTDOWN"):
                messagebox.showinfo("✅ Comando Enviado", "Apagado programado en 60 segundos")

    def pedir_info(self):
        self.enviar_comando_con_respuesta("SYSINFO")

    def iniciar_keylogger(self):
        self.enviar_comando_con_respuesta("START_KEYLOG")

    def detener_keylogger(self):
        self.enviar_comando_con_respuesta("STOP_KEYLOG")

    def obtener_keylog(self):
        self.enviar_comando_con_respuesta("GET_KEYLOG")

    def test_conexion(self):
        self.enviar_comando_con_respuesta("PING")

    def cerrar(self):
        """Limpia recursos al cerrar"""
        self.running = False
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass
        if hasattr(self, 'server_socket'):
            try:
                self.server_socket.close()
            except:
                pass
        self.root.destroy()

if __name__ == "__main__":
    print("=== PANEL DE ADMINISTRACIÓN REMOTA ===")
    print(f"Servidor iniciado en {HOST}:{PORT}")
    print("Esperando conexión del cliente...")
    print("Asegúrate de ejecutar primero el cliente.py")
    print("Presiona Ctrl+C para salir\n")
    
    root = tk.Tk()
    app = AdminPanel(root)
    root.protocol("WM_DELETE_WINDOW", app.cerrar)
    root.mainloop()