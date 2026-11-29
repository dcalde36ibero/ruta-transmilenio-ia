"""Base de conocimiento: hechos y reglas lógicas del sistema de transporte masivo."""

# Hechos: estacion(nombre, x, y) -> coordenadas aproximadas (km) para la heurística
ESTACIONES = {
    "Portal Norte": (0, 12),
    "Calle 100": (0, 9),
    "Calle 72": (0, 7),
    "Calle 45": (0, 5),
    "Calle 26": (0, 3.5),
    "Av. Jiménez": (0, 2),
    "Tercer Milenio": (0, 0.5),
    "Portal Sur": (0, -6),
    "Portal 80": (-6, 6),
    "Av. Chile": (-3, 7),
    "Ricaurte": (-1.5, 1.5),
    "NQS Calle 75": (-1.5, 7.5),
    "Portal Américas": (-7, -2),
    "Banderas": (-4, 0),
}

# Hechos: conecta(linea, origen, destino, minutos) -> tramo directo entre estaciones contiguas
TRAMOS = [
    ("Troncal Caracas", "Portal Norte", "Calle 100", 6),
    ("Troncal Caracas", "Calle 100", "Calle 72", 5),
    ("Troncal Caracas", "Calle 72", "Calle 45", 4),
    ("Troncal Caracas", "Calle 45", "Calle 26", 4),
    ("Troncal Caracas", "Calle 26", "Av. Jiménez", 3),
    ("Troncal Caracas", "Av. Jiménez", "Tercer Milenio", 3),
    ("Troncal Caracas", "Tercer Milenio", "Portal Sur", 18),
    ("Troncal 80", "Portal 80", "Av. Chile", 8),
    ("Troncal 80", "Av. Chile", "NQS Calle 75", 4),
    ("Troncal NQS", "NQS Calle 75", "Calle 45", 7),
    ("Troncal NQS", "Calle 45", "Ricaurte", 6),
    ("Troncal Américas", "Portal Américas", "Banderas", 8),
    ("Troncal Américas", "Banderas", "Ricaurte", 6),
    ("Troncal Américas", "Ricaurte", "Tercer Milenio", 5),
]

# Estaciones donde se puede hacer transbordo (derivable, pero se declara explícito)
PENALIZACION_TRANSBORDO = 4  # minutos


def hechos_conecta():
    """Regla 1: conecta(A,B,L,T) <- tramo(L,A,B,T)  y  conecta(B,A,L,T) <- tramo(L,A,B,T) (simetría)."""
    base = []
    for linea, a, b, t in TRAMOS:
        base.append((a, b, linea, t))
        base.append((b, a, linea, t))
    return base


def lineas_de(estacion):
    """Regla 2: linea_en(E,L) <- conecta(E,_,L,_)."""
    return {l for a, _, l, _ in hechos_conecta() if a == estacion}


def es_transbordo(estacion):
    """Regla 3: transbordo(E) <- linea_en(E,L1) ^ linea_en(E,L2) ^ L1 != L2."""
    return len(lineas_de(estacion)) > 1
