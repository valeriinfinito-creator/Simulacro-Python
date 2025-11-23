# main.py
from usuarios import login
import equipos
import prestamos
import reportes

def menu_principal():
    while True:
        print('MENU PRINCIPAL TECHLAB')
        print('1. Gestionar equipos')
        print('2. Solicitar préstamo')
        print('3. Procesar solicitudes (aprobar/rechazar)')
        print('4. Registrar devolución')
        print('5. Historial (por equipo/usuario)')
        print('6. Exportar reporte por mes/año')
        print('7. Salir')
        opc = input('Opción: ').strip()
        if opc == '1':
            sub = input('\n(A) Registrar equipo  (B) Listar equipos  (C) Consultar por ID\nSeleccione: ').strip().upper()
            if sub == 'A':
                equipos.registrar_equipo()
            elif sub == 'B':
                equipos.listar_equipos()
            elif sub == 'C':
                equipos.consultar_equipo_por_id()
            else:
                print('Opción inválida')
        elif opc == '2':
            prestamos.solicitar_prestamo()
        elif opc == '3':
            prestamos.listar_solicitudes_pendientes()
        elif opc == '4':
            prestamos.registrar_devolucion()
        elif opc == '5':
            prestamos.historial_por_equipo_o_usuario()
        elif opc == '6':
            try:
                mes = int(input('Mes (1-12): ').strip())
                anio = int(input('Año (YYYY): ').strip())
                reportes.exportar_reporte_mes_anio(mes, anio)
            except ValueError:
                print('Mes o año inválido')
        elif opc == '7':
            print('Saliendo')
            break
        else:
            print('Opción inválida')

if __name__ == '__main__':
    print('TechLab Inventory Console')
    if login():
        menu_principal()
# main.py
from usuarios import login
import equipos
import prestamos
import reportes

def menu_principal():
    while True:
        print('MENU PRINCIPAL TECHLAB')
        print('1. Gestionar equipos')
        print('2. Solicitar préstamo')
        print('3. Procesar solicitudes (aprobar/rechazar)')
        print('4. Registrar devolución')
        print('5. Historial (por equipo/usuario)')
        print('6. Exportar reporte por mes/año')
        print('7. Salir')
        opc = input('Opción: ').strip()
        if opc == '1':
            sub = input('\n(A) Registrar equipo  (B) Listar equipos  (C) Consultar por ID\nSeleccione: ').strip().upper()
            if sub == 'A':
                equipos.registrar_equipo()
            elif sub == 'B':
                equipos.listar_equipos()
            elif sub == 'C':
                equipos.consultar_equipo_por_id()
            else:
                print('Opción inválida.')
        elif opc == '2':
            prestamos.solicitar_prestamo()
        elif opc == '3':
            prestamos.listar_solicitudes_pendientes()
        elif opc == '4':
            prestamos.registrar_devolucion()
        elif opc == '5':
            prestamos.historial_por_equipo_o_usuario()
        elif opc == '6':
            try:
                mes = int(input('Mes (1-12): ').strip())
                anio = int(input('Año (YYYY): ').strip())
                reportes.exportar_reporte_mes_anio(mes, anio)
            except ValueError:
                print('Mes o año inválido')
        elif opc == '7':
            print('Saliendo')
            break
        else:
            print('Opción inválida')

if __name__ == '__main__':
    print('TechLab Inventory Console')
    if login():
        menu_principal()
