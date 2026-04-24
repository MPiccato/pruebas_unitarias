import allure
from src.sumar import sumar
from src.restar import restar



@allure.feature("Operaciones Matemáticas")
@allure.story("Test para operaciones matemáticas")
@allure.title("Test para sumar")
def test_sumar():
    assert sumar(3,5) == 8

@allure.feature("Operaciones Matemáticas")
@allure.story("Test para operaciones matemáticas")
@allure.title("Test para restar")
def test_restar():
    assert restar(10,4) == 6

    

 