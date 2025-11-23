# equipos.py
import csv, os
from datetime import datetime

EQUIPOS_CSV = 'equipos.csv'
FIELDNAMES = ['equipo_id','nombre_equipo','categoria','estado_actual','fecha_registro','descripcion']

def leer_equipos():
    equipos = {}
    if not os.path.exists(EQUIPOS_CSV):
        with open(EQUIPOS_CSV, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
        return equipos
    with open(EQUIPOS_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            equipos[row['equipo_id']] = row
    return equipos

def guardar_equipos(equipos):
    with open(EQUIPOS_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for eid in sorted(equipos.keys(), key=lambda x: int(x)):
            writer.writerow(equipos[eid])

def generar_nuevo_id(equipos):
    if not equipos:
        return '1'
    nums = [int(x) for x in equipos.keys()]
    return str(max(nums) + 1)

def registrar_equipo():
    equipos = leer_equipos()
    nuevo_id = generar_nuevo_id(equipos)
    nombre = input('Nombre del equipo: ').strip()
    if not nombre:
        print('Nombre obligatorio')
        return
    categoria = input('Categoría: ').strip()
    descripcion = input('Descripción (opcional): ').strip()
    fecha_registro = datetime.now().strftime('%Y-%m-%d')
    estado = 'DISPONIBLE'

    equipos[nuevo_id] = {
        'equipo_id': nuevo_id,
        'nombre_equipo': nombre,
        'categoria': categoria,
        'estado_actual': estado,
        'fecha_registro': fecha_registro,
        'descripcion': descripcion
    }
    guardar_equipos(equipos)
    print(f'Equipo registrado con ID {nuevo_id}.')

def listar_equipos():
    equipos = leer_equipos()
    if not equipos:
        print('No hay equipos registrados.')
        return
    print('ID | Nombre | Categoria | Estado')
    print('---------')
    for eid in sorted(equipos.keys(), key=lambda x: int(x)):
        d = equipos[eid]
        print(f"{eid} | {d.get('nombre_equipo','')} | {d.get('categoria','')} | {d.get('estado_actual','')}")

def consultar_equipo_por_id():
    equipos = leer_equipos()
    q = input('ID del equipo: ').strip()
    e = equipos.get(q)
    if not e:
        print('Equipo no encontrado')
        return
    print('\n' + '-'*40)
    for k in FIELDNAMES:
        print(f'{k}: {e.get(k,"") }')
    print('-'*40)

def cambiar_estado_equipo(equipo_id, nuevo_estado):
    equipos = leer_equipos()
    e = equipos.get(str(equipo_id))
    if not e:
        return False
    e['estado_actual'] = nuevo_estado
    guardar_equipos(equipos)
    return True
