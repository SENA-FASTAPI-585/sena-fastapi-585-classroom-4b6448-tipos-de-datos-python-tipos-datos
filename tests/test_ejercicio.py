import runpy

def cargar():
    return runpy.run_path("ejercicio.py")

def test_entero():
    data = cargar()
    assert data["entero"] == 42
    assert type(data["entero"]) is int

def test_decimal():
    data = cargar()
    assert data["decimal"] == 3.14159
    assert type(data["decimal"]) is float

def test_texto():
    data = cargar()
    assert data["texto"] == "Python"

def test_booleano():
    data = cargar()
    assert data["booleano"] is True

def test_conversiones():
    data = cargar()

    assert data["entero_texto"] == "42"
    assert type(data["entero_texto"]) is str

    assert data["decimal_entero"] == 3
    assert type(data["decimal_entero"]) is int

    assert data["texto_lista"] == ['P','y','t','h','o','n']

    assert data["booleano_entero"] == 1