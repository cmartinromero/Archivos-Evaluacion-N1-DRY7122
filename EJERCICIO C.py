import json
import time

with open('myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)

token_valor = ourjson['token']
print(f"Token: {token_valor}")

tiempo_actual = time.time()
tiempo_expiracion = ourjson['expires']
segundos_restantes = tiempo_expiracion - tiempo_actual

if segundos_restantes > 0:
    horas = int(segundos_restantes // 3600)
    minutos = int((segundos_restantes % 3600) // 60)
    print(f"Tiempo restante: {horas} horas, {minutos} minutos y {int(segundos_restantes % 60)} segundos")
else:
    print("El token ya ha caducado.")