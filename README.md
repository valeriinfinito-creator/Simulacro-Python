TechLab Inventory Console – Gestión de equipos tecnológicos
1. Datos de la persona

Nombre: Valeria Ibarra
Curso: Desarrollo de Software
Proyecto: Sistema de inventario y préstamos para TechLab 

2. Descripción general

Este proyecto es una aplicación en consola que permite gestionar los equipos tecnológicos del Laboratorio de Innovación Tecnológica (TechLab).
El objetivo es reemplazar el manejo manual (papel y Excel) y evitar errores en:

Saber qué equipos están disponibles o prestados.

Controlar por cuánto tiempo puede pedir un equipo cada tipo de usuario.

Identificar cuándo un equipo se devuelve tarde.

Consultar historial por usuario o por equipo.

Generar reportes mensuales en CSV.

La aplicación funciona mediante archivos CSV, donde se guarda toda la información sin usar bases de datos.

3. Cómo ejecutar el programa

Asegúrate de que todos los archivos .py estén en la misma carpeta:

main.py

usuarios.py

equipos.py

prestamos.py

reportes.py

Deben existir también los CSV requeridos (ver sección siguiente)

Ejecuta el programa desde la consola:

python main.py


Inicia sesión usando el usuario ADMIN registrado en usuarios.csv

4. Archivos CSV necesarios

El sistema utiliza tres archivos CSV obligatorios:

usuarios.csv

Solo debe tener un usuario administrador.
Columnas:

usuario

contrasena

rol (solo “ADMIN”)

equipos.csv

Guarda los equipos del laboratorio.
Columnas mínimas:

equipo_id

nombre_equipo

categoria

estado_actual (DISPONIBLE, PRESTADO, MANTENIMIENTO)

fecha_registro

descripcion (opcional)

prestamos.csv

Registra solicitudes, aprobaciones, devoluciones y retrasos.
Columnas:

prestamo_id

equipo_id

nombre_equipo

usuario_prestatario

tipo_usuario

fecha_solicitud

fecha_prestamo

fecha_devolucion

dias_autorizados

dias_reales_usados

retraso (SI/NO)

estado

mes

anio

5. Reglas de préstamo (TechLab)
Tiempo máximo según tipo de usuario

Estudiante: 3 días

Instructor: 7 días

Administrativo: 10 días

El sistema valida que los días solicitados no excedan estos límites.

Disponibilidad del equipo

Un equipo solo puede prestarse si:

Está en estado DISPONIBLE

No tiene préstamos pendientes sin devolver

Si no cumple estas condiciones, el préstamo es rechazado.

Cálculo del retraso

Cuando el usuario devuelve un equipo:

días_reales_usados = fecha_devolucion – fecha_prestamo


Si el usuario se pasa del tiempo autorizado, el sistema marca “SI” en retraso.

6. Estructura del proyecto

main.py          → Menú principal y flujo del programa
usuarios.py      → Validación del administrador y login
equipos.py       → Registro, consulta y listado de equipos
prestamos.py     → Solicitudes, aprobaciones, devoluciones
reportes.py      → Generación de reportes CSV por mes/año

usuarios.csv
equipos.csv
prestamos.csv

7. Limitaciones del proyecto

No tiene interfaz gráfica, solo consola.

El sistema solo maneja un usuario administrador.

No valida si el CSV está dañado o con formato incorrecto.

No usa base de datos, todo depende de los archivos CSV.

8. Posibles mejoras futuras

Permitir varios administradores con diferentes permisos. <!--Por ejemplo un rol de solicitante que permita aolicitar un préstamo pero no pueda aprobarlo-->

Crear interfaz gráfica (GUI) o versión web. <!-- Que se pueda hacer una interfaz de usuario, para mejor calidad al cliente -->

Conectar el sistema a una base de datos real. <!-- Que los datos de préstamos, usuarios y equipos se consuman de una base de datos y no de archivos csv -->