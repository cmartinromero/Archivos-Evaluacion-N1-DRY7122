import requests
import unittest

def obtener_datos_dispositivo(device_id):
    url = f"https://jsonplaceholder.typicode.com/users/{device_id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None

class TestMonitoreoSDN(unittest.TestCase):

    def test_tipo_dato_diccionario(self):
        datos = obtener_datos_dispositivo(1)
        self.assertIsInstance(datos, dict)

    def test_integridad_atributos(self):
        datos = obtener_datos_dispositivo(1)
        self.assertIn('username', datos)

    def test_valor_maestro_especifico(self):
        device_id = 1
        valor_esperado_username = "Bret"
        datos = obtener_datos_dispositivo(device_id)
        self.assertEqual(datos.get('username'), valor_esperado_username)

if __name__ == '__main__':
    unittest.main()