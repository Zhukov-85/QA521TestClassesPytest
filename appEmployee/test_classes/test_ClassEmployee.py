import pytest


def test_01_get_employee_list(employee_class, employee_object):
    assert len(employee_class.get_employee_list()) == 1


def test_02_name(employee_object):
    assert employee_object.name == 'test'


def test_03_surname(employee_object):
    assert employee_object.surname == 'testov'


def test_04_phone(employee_object):
    assert employee_object.phone == 'test_phone'


def test_05_surname_setter(employee_object):
    employee_object.surname = 'testov new'
    assert employee_object.surname == 'testov new'
    with pytest.raises(ValueError):
        employee_object.surname = 3
    with pytest.raises(ValueError):
        employee_object.surname = 'name123'
    assert employee_object.surname == 'testov new'

def test_06_obtain_salary(employee_object):
    assert employee_object.obtain_salary(50000) == 'Работник test testov, получил зарплату 50000'


def test_07_display_employees_data(employee_class):
    assert employee_class.display_employees_data() is False
    assert employee_class('test', 'testov', 'test_phone').display_employees_data() is True

def test_08_fire_employee(employee_class, employee_object):
    assert len(employee_class.get_employee_list()) == 1
    assert employee_object.fire_employee() == 'Сотрудник test testov был уволен'
    assert employee_object.fire_employee() == 'Сотрудника test testov уже уволили'
    assert len(employee_class.get_employee_list()) == 0

