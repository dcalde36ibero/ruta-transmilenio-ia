"""Motor de inferencia (encadenamiento hacia adelante) y búsqueda A* sobre el grafo derivado."""
import heapq
import math
from collections import defaultdict
import conocimiento as kb


def construir_grafo():
    """Deriva el grafo aplicando la regla conecta/4 sobre los hechos."""
    g = defaultdict(list)
    for a, b, linea, t in kb.hechos_conecta():
        g[a].append((b, linea, t))
    return g


def heuristica(a, b):
    """Distancia euclídea / velocidad máxima (60 km/h = 1 km/min): admisible."""
    (x1, y1), (x2, y2) = kb.ESTACIONES[a], kb.ESTACIONES[b]
    return math.hypot(x1 - x2, y1 - y2) / 1.0


def mejor_ruta(origen, destino):
    """A* sobre estados (estacion, linea_actual). Regla 4:
    costo(A->B) = t + PENALIZACION_TRANSBORDO si la línea cambia."""
    if origen not in kb.ESTACIONES or destino not in kb.ESTACIONES:
        raise ValueError("Estación desconocida en la base de conocimiento.")
    grafo = construir_grafo()
    inicio = (origen, None)
    frontera = [(heuristica(origen, destino), 0, inicio)]
    costos = {inicio: 0}
    previo = {}
    while frontera:
        _, g, estado = heapq.heappop(frontera)
        est, linea = estado
        if est == destino:
            return _reconstruir(previo, estado, g)
        if g > costos.get(estado, math.inf):
            continue
        for vecino, l2, t in grafo[est]:
            extra = kb.PENALIZACION_TRANSBORDO if linea and l2 != linea else 0
            ng = g + t + extra
            nuevo = (vecino, l2)
            if ng < costos.get(nuevo, math.inf):
                costos[nuevo] = ng
                previo[nuevo] = (estado, extra > 0)
                heapq.heappush(frontera, (ng + heuristica(vecino, destino), ng, nuevo))
    return None


def _reconstruir(previo, estado, costo):
    camino = [estado]
    transbordos = []
    while estado in previo:
        estado, hubo = previo[estado]
        if hubo:
            transbordos.append(camino[-1][0] if False else estado[0])
        camino.append(estado)
    camino.reverse()
    pasos = [(e, l) for e, l in camino]
    return {"costo_min": costo, "pasos": pasos}


def explicar(res):
    """Genera instrucciones legibles para el usuario."""
    if not res:
        return "No existe ruta."
    pasos = res["pasos"]
    out, linea_act = [], None
    for i in range(1, len(pasos)):
        est, linea = pasos[i]
        if linea != linea_act:
            out.append(f"Toma la {linea} desde {pasos[i-1][0]}.")
            linea_act = linea
    out.append(f"Baja en {pasos[-1][0]}.")
    estaciones = " -> ".join(e for e, _ in pasos)
    return f"Ruta: {estaciones}\n" + "\n".join(out) + f"\nTiempo estimado: {res['costo_min']} min"
