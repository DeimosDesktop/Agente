📋 Resumen del Proyecto.
Este proyecto consiste en un sistema completo de administración remota compuesto por un agente cliente y un panel de control servidor. Desarrollado en Python, permite gestionar equipos de forma remota mediante comandos enviados a través de una conexión TCP/IP.

🤖 Cliente (Agente Remoto).
El agente cliente es un programa que se ejecuta en el equipo a administrar. Se conecta automáticamente al servidor y espera instrucciones, ejecutando comandos de administración remota.

Características Principales.
🔄 Conexión Robusta.
* Reintentos automáticos de conexión (hasta 10 intentos)
* Sistema de reconexión inteligente tras caídas de red.
* Timeouts configurados para evitar bloqueos.

⌨️ Keylogger Integrado
Captura todas las pulsaciones de teclado.
* Diferencia entre teclas normales y especiales (Enter, Espacio, Ctrl, etc.).
* Ejecución en hilo independiente (no bloquea otras funciones).
* Almacenamiento local en archivo keylog.txt.
* Límite de 10,000 caracteres para envíos.

📋 Comandos Soportados.
ALERTA - Muestra mensaje visual en el equipo remoto.
SHUTDOWN - Programa apagado del sistema (60 segundos).
SYSINFO - Recopila información del hardware y sistema operativo.
START_KEYLOG / STOP_KEYLOG - Control del keylogger.
GET_KEYLOG - Envía el registro de teclas al servidor.
PING - Verifica el estado de la conexión.

🖥️ Compatibilidad Multiplataforma.
Soporte para Windows y Linux.
Detección automática del sistema operativo.
Adaptación de comandos según la plataforma.

______________________________________________


🖥️ Servidor (Panel de Administración).
El servidor proporciona una interfaz gráfica (GUI) que permite al administrador controlar todos los agentes conectados. Desarrollado con Tkinter, ofrece una experiencia visual intuitiva.

🎨 Interfaz Gráfica Intuitiva.

* Ventana principal con diseño claro y organizado.
* Indicadores visuales de estado de conexión.
* Botones habilitados/deshabilitados según conexión.
* Área de log con timestamp para seguimiento de eventos.

📊 Gestión de Conexiones.

* Servidor TCP/IP en hilo separado (no bloquea la UI).
* Acepta un cliente a la vez (diseño educativo).
* Timeouts para evitar bloqueos indefinidos.
* Limpieza automática de recursos al cerrar.

📨 Sistema de Comandos.

* Botones dedicados para cada función administrativa
* Confirmaciones antes de acciones críticas (apagado)
* Envío de comandos con y sin espera de respuesta
* Procesamiento asíncrono de respuestas mediante colas


📝 Visualización de Datos.

* Área de log para mensajes del sistema
* Ventanas emergentes para mostrar información detallada
* Formato estructurado para respuestas del cliente
* Límite de caracteres en visualización para rendimiento

⚠️ Consideraciones de Seguridad.
Este proyecto es EDUCATIVO y no debe usarse sin autorización explícita. Mirpas.com no se hace responsable del mal uso de esta aplicación.
Para un uso en producción, se recomienda:

* Cifrado de comunicaciones (SSL/TLS).
* Autenticación de clientes.
* Sistema de logs con auditoría.
* Controles de acceso y permisos.
* Ocultamiento de información sensible.
