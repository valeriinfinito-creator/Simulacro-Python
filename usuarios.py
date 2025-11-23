# usuarios.py
import csv
from getpass import getpass
import os
import sys

USUARIOS_CSV = 'usuarios.csv'

def cargar_admin():
    if not os.path.exists(USUARIOS_CSV):
        print(f'Archivo {USUARIOS_CSV} no encontrado. Asegúrate de tenerlo en la misma carpeta que main.py')
        return None
    with open(USUARIOS_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            return row
    return None

def login():
    admin = cargar_admin()
    if not admin:
        return False
    intentos = 0
    while intentos < 3:
        usuario = input('Usuario: ').strip()
        contrasena = getpass('Contraseña: ').strip()
        if usuario == admin.get('usuario') and contrasena == admin.get('contrasena'):
            print('Login correcto. Bienvenido')
            return True
        else:
            intentos += 1
            print(f'Credenciales incorrectas. Intentos: {intentos}/3')
    print('Máximo de intentos alcanzado. Saliendo')
    sys.exit()
