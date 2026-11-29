from motor import mejor_ruta
import conocimiento as kb


def test_misma_estacion():
    assert mejor_ruta("Calle 72", "Calle 72")["costo_min"] == 0


def test_ruta_directa():
    assert mejor_ruta("Calle 100", "Calle 72")["costo_min"] == 5


def test_con_transbordo():
    r = mejor_ruta("Portal 80", "Tercer Milenio")
    assert r and r["costo_min"] > 0


def test_transbordo_regla():
    assert kb.es_transbordo("Ricaurte")
    assert not kb.es_transbordo("Portal Norte")
