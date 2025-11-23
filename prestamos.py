# prestamos.py
import csv, os
from datetime import datetime
from equipos import leer_equipos, cambiar_estado_equipo

PRESTAMOS_CSV = 'prestamos.csv'
FIELDNAMES = ['prestamo_id','equipo_id','nombre_equipo','usuario_prestatario','tipo_usuario','fecha_solicitud','fecha_prestamo','fecha_devolucion','dias_autorizados','dias_reales_usados','retraso','estado','mes','anio']

TIEMPOS_MAX = {
    'ESTUDIANTE': 3,
    'INSTRUCTOR': 7,
    'ADMINISTRATIVO': 10
}

def leer_prestamos():
    prestamos = []
    if not os.path.exists(PRESTAMOS_CSV):
        with open(PRESTAMOS_CSV, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
        return prestamos
    with open(PRESTAMOS_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            prestamos.append(row)
    return prestamos

def guardar_prestamos(prestamos):
    with open(PRESTAMOS_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for p in prestamos:
            writer.writerow(p)

def generar_prestamo_id(prestamos):
    if not prestamos:
        return '1'
    nums = [int(p['prestamo_id']) for p in prestamos if p.get('prestamo_id') and p['prestamo_id'].isdigit()]
    return str(max(nums) + 1) if nums else '1'

def equipo_tiene_prestamo_pendiente(equipo_id):
    prestamos = leer_prestamos()
    for p in prestamos:
        if p['equipo_id'] == str(equipo_id) and p['estado'] in ('PENDIENTE','APROBADO') and not p.get('fecha_devolucion'):
            return True
    return False

def solicitar_prestamo():
    equipos = leer_equipos()
    disponibles = [(eid, d) for eid,d in equipos.items() if d.get('estado_actual','') == 'DISPONIBLE']
    if not disponibles:
        print('No hay equipos DISPONIBLES para solicitar')
        return
    print('Equipos disponibles:')
    for eid,d in disponibles:
        print(f"{eid} - {d.get('nombre_equipo','')} ({d.get('categoria','')})")

    equipo_id = input('ID del equipo a solicitar: ').strip()
    equipo = equipos.get(equipo_id)
    if not equipo or equipo.get('estado_actual') != 'DISPONIBLE':
        print('Equipo no disponible o no existe')
        return
    if equipo_tiene_prestamo_pendiente(equipo_id):
        print('Este equipo tiene una solicitud pendiente o está prestado. No se puede solicitar ahora')
        return

    usuario = input('Nombre del solicitante: ').strip()
    tipo = input('Tipo de usuario (ESTUDIANTE/INSTRUCTOR/ADMINISTRATIVO): ').strip().upper()
    if tipo not in TIEMPOS_MAX:
        print('Tipo de usuario inválido')
        return
    fecha_prestamo = input('Fecha de préstamo (YYYY-MM-DD): ').strip()
    try:
        fecha_prestamo_dt = datetime.strptime(fecha_prestamo, '%Y-%m-%d')
    except ValueError:
        print('Formato de fecha inválido. Use YYYY-MM-DD')
        return
    try:
        dias_solicitados = int(input('Días solicitados: ').strip())
    except ValueError:
        print('Días solicitados deben ser un número')
        return
    if dias_solicitados > TIEMPOS_MAX[tipo]:
        print(f'Solicitud excede máximo para {tipo} ({TIEMPOS_MAX[tipo]} días). Rechazado automáticamente.')
        return

    prestamos = leer_prestamos()
    pid = generar_prestamo_id(prestamos)
    fecha_solicitud = datetime.now().strftime('%Y-%m-%d')
    mes = fecha_prestamo_dt.month
    anio = fecha_prestamo_dt.year

    nueva = {
        'prestamo_id': pid,
        'equipo_id': equipo_id,
        'nombre_equipo': equipo.get('nombre_equipo',''),
        'usuario_prestatario': usuario,
        'tipo_usuario': tipo,
        'fecha_solicitud': fecha_solicitud,
        'fecha_prestamo': fecha_prestamo,
        'fecha_devolucion': '',
        'dias_autorizados': str(dias_solicitados),
        'dias_reales_usados': '',
        'retraso': 'NO',
        'estado': 'PENDIENTE',
        'mes': str(mes),
        'anio': str(anio)
    }
    prestamos.append(nueva)
    guardar_prestamos(prestamos)
    print(f'Prestamo registrado con ID {pid} en estado PENDIENTE')

def listar_solicitudes_pendientes():
    prestamos = leer_prestamos()
    pendientes = [p for p in prestamos if p['estado'] == 'PENDIENTE']
    if not pendientes:
        print('No hay solicitudes PENDIENTES')
        return
    print('\nSolicitudes PENDIENTES:')
    for p in pendientes:
        print(f"ID {p['prestamo_id']} - Equipo {p['equipo_id']} - {p['nombre_equipo']} - Solicitante: {p['usuario_prestatario']} - Fecha pedido: {p['fecha_solicitud']}")

    pid = input('ID de la solicitud a procesar: ').strip()
    sel = next((x for x in pendientes if x['prestamo_id'] == pid), None)
    if not sel:
        print('Solicitud no encontrada')
        return

    decision = input('Aprobar (A) / Rechazar (R): ').strip().upper()
    prestamos_all = leer_prestamos()
    for p in prestamos_all:
        if p['prestamo_id'] == pid:
            if decision == 'A':
                p['estado'] = 'APROBADO'
                cambiar_estado_equipo(p['equipo_id'], 'PRESTADO')
                print('Solicitud APROBADA y equipo marcado como PRESTADO')
            else:
                p['estado'] = 'RECHAZADO'
                print('Solicitud RECHAZADA')
            guardar_prestamos(prestamos_all)
            return

def registrar_devolucion():
    prestamos = leer_prestamos()
    activos = [p for p in prestamos if p['estado'] == 'APROBADO' and not p.get('fecha_devolucion')]
    if not activos:
        print('No hay préstamos APROBADOS pendientes de devolución')
        return
    print('Préstamos activos:')
    for p in activos:
        print(f"ID {p['prestamo_id']} - Equipo {p['equipo_id']} - Solicitante: {p['usuario_prestatario']} - Fecha prestamo: {p['fecha_prestamo']}")

    pid = input('ID de préstamo a devolver: ').strip()
    sel = next((x for x in activos if x['prestamo_id'] == pid), None)
    if not sel:
        print('Préstamo no encontrado.')
        return

    fecha_devolucion = input('Fecha de devolución (YYYY-MM-DD): ').strip()
    try:
        fd_dt = datetime.strptime(fecha_devolucion, '%Y-%m-%d')
        fp_dt = datetime.strptime(sel['fecha_prestamo'], '%Y-%m-%d')
    except ValueError:
        print('Formato de fecha inválido. Use YYYY-MM-DD')
        return

    dias_reales = (fd_dt - fp_dt).days
    try:
        dias_aut = int(sel.get('dias_autorizados') or 0)
    except ValueError:
        dias_aut = 0

    retraso = 'SI' if dias_reales > dias_aut else 'NO'

    for p in prestamos:
        if p['prestamo_id'] == pid:
            p['fecha_devolucion'] = fecha_devolucion
            p['dias_reales_usados'] = str(dias_reales)
            p['retraso'] = retraso
            p['estado'] = 'DEVUELTO'
            guardar_prestamos(prestamos)
            cambiar_estado_equipo(p['equipo_id'], 'DISPONIBLE')
            print(f'Devolución registrada. Días usados: {dias_reales}. Retraso: {retraso}')
            return

def historial_por_equipo_o_usuario():
    prestamos = leer_prestamos()
    opc = input('Buscar por Equipo (E) o por Usuario (U): ').strip().upper()
    if opc == 'E':
        eid = input('ID del equipo: ').strip()
        filtrado = [p for p in prestamos if p['equipo_id'] == eid]
    else:
        user = input('Nombre del usuario: ').strip()
        filtrado = [p for p in prestamos if p['usuario_prestatario'].lower() == user.lower()]

    if not filtrado:
        print('No se encontraron registros')
        return
    for p in filtrado:
        print('-'*40)
        print(f"ID: {p['prestamo_id']} | Equipo: {p['equipo_id']} - {p['nombre_equipo']}")
        print(f"Usuario: {p['usuario_prestatario']} ({p['tipo_usuario']})")
        print(f"Fecha prestamo: {p['fecha_prestamo']} | Fecha devolucion: {p['fecha_devolucion']}")
        print(f"Dias autorizados: {p['dias_autorizados']} | Dias reales: {p['dias_reales_usados']} | Retraso: {p['retraso']}")
        print(f"Estado: {p['estado']} | Mes: {p['mes']} | Año: {p['anio']}")
