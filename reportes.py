# reportes.py
import csv
from prestamos import leer_prestamos
import os

def exportar_reporte_mes_anio(mes, anio):
    prestamos = leer_prestamos()
    filtrados = [p for p in prestamos if p['estado'] == 'DEVUELTO' and int(p.get('mes') or 0) == int(mes) and int(p.get('anio') or 0) == int(anio)]
    if not filtrados:
        print('No hay préstamos DEVUELTOS para ese mes y año')
        return
    nombre = f'reporte_prestamos_{anio}_{str(mes).zfill(2)}.csv'
    fieldnames = ['prestamo_id','equipo_id','nombre_equipo','usuario_prestatario','tipo_usuario','dias_autorizados','dias_reales_usados','retraso','estado','mes','anio']
    with open(nombre, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for p in filtrados:
            row = {k: p.get(k,'') for k in fieldnames}
            writer.writerow(row)
    print(f'Reporte exportado: {os.path.abspath(nombre)}')
