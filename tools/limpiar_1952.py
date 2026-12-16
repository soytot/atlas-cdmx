"""Quita de la mancha de 1952 las piezas sueltas que, vistas una por una contra las hojas 71, 72 y 87, no son colonia ni pueblo.
Los numeros son la posicion de la pieza en el MultiPolygon de 1952 ANTES de quitar (orden de data/mancha.geojson al 16/12/2026, commit ef25b20).
Uso: python3 tools/limpiar_1952.py   (lee y reescribe data/mancha.geojson)"""
import json
from shapely.geometry import shape, mapping
QUITAR = {
 13: "instalacion militar (Defensa Nacional), sin manzanas",
 12: "calle en bucle junto a Ciudad Militar, sin manzanas ni casas",
 9: "ladera con curvas de nivel, sin calles",
 15: "franja vacia junto al Arco de Silva y la barranca",
 14: "cuartel y construcciones sueltas (Cuartel, Huizachal)",
 17: "pista y terreno del Aero Club",
 16: "borde de Lomas de Sotelo con manzanas vacias de trazo discontinuo",
 11: "Hipodromo de las Americas: solo calles de trazo discontinuo, sin casas",
 18: "tanques de la Refineria de Azcapotzalco",
 38: "manzana vacia entre vias del tren (Sta. Cecilia, zona industrial)",
 39: "Zona Industrial: patio de vias, vacio",
 60: "glorieta con calles de trazo discontinuo junto a Lindavista, sin casas",
 56: "campos con canales de riego",
 59: "patio de vias entre Granjas Modernas y Tres Estrellas",
 44: "potrero con parcelas vacias al sur de la via (Juan Escutia)",
 27: "Ciudad Universitaria",
 0: "ladera de Magdalena Contreras sin casas (curvas de nivel y via del tren)",
 6: "1.1 ha dentro de Ciudad Universitaria (menos de 5 ha)",
}
if __name__ == '__main__':
    p = 'data/mancha.geojson'; m = json.load(open(p))
    f = [x for x in m['features'] if x['properties']['year'] == 1952][0]
    polys = f['geometry']['coordinates']
    assert len(polys) == 62
    f['geometry']['coordinates'] = [q for i, q in enumerate(polys) if i not in QUITAR]
    open(p, 'w').write(json.dumps(m, ensure_ascii=False, separators=(',', ':')))
