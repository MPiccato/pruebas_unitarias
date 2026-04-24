import allure
from src.obtener_nombres_animales import obtener_nombres_animales



@allure.feature("Obtener Nombres de Animales")
@allure.story("Test para obtener nombres de animales")
@allure.title("Test para obtener nombres de animales")
def test_obtener_nombres_animales():
    animales = [
        {'nombre': 'Perro', 'especie': 'Canino'},
        {'nombre': 'Gato', 'especie': 'Felino'},
        {'nombre': 'Pájaro', 'especie': 'Aves'}
    ]
    nombres = obtener_nombres_animales(animales)
    assert nombres == ['Perro', 'Gato', 'Pájaro']
