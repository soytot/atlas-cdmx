"""Tarea 1 del 16/12/2026: Polanco contra la hoja 71 de la carta de 1952.
Pone year=1952, year_tipo=ya_existe en los tramos comprobados y actualiza las notas de los 3 sin fecha."""
import json, csv, collections
FUENTE = ("Carta táctica del Valle de México 1:25,000, Comisión Cartográfica Militar, hoja Cd. México 14Q-h(71), "
          "terminada y publicada en 1952 (UC Berkeley Library, registro 105339)")
P = json.load(open('data/polanco_streets.geojson'))
Z = json.load(open('data/zm_main_roads.geojson'))
zid = {f['properties']['id']: f for f in Z['features']}

def last(i): return str(i)
carvajal = None
# ---- tramos con carta 1952 comprobada ----
G = {}  # id -> (conf, nota)
n_cerv = ("En la carta de 1952 la calle está dibujada con trazo continuo y camellón en este eje. "
          "También está en la Guía Roji de 1955.")
for i in (867199950, 867199953, 867199955, 868770143, 871512778, 896060919):
    G[i] = ('media', n_cerv)
G[285128870] = ('alta', "En la carta de 1952 la calle está dibujada con trazo continuo entre el río y la vía del Ferrocarril de Cuernavaca. También está en la Guía Roji de 1955.")
G[25038809] = ('alta', "En la carta de 1952 la calle está dibujada con trazo continuo entre manzanas, hasta la vía del Ferrocarril de Cuernavaca. También está en la Guía Roji de 1955.")
n_mol = ("En la carta de 1952 hay una avenida dibujada con trazo continuo en este eje, entre la vía del Ferrocarril de Cuernavaca y la glorieta de Chapultepec; "
         "el trazo actual coincide con ella a unos 10 m. La carta no rotula el nombre.")
for i in (25019965, 1148970869, 1148984835, 938572476, 1148992492, 1148992493, 1181248753, 1181248757):
    G[i] = ('media', n_mol)
n_av = ("En la carta de 1952 hay una vía ancha de trazo grueso continuo en este eje, de Loma los Morales hacia el sur; el trazo actual, de dos cuerpos, coincide con ella. "
        "La fecha asignada antes es la del boulevard actual, no la de la primera calle. La carta no rotula el nombre.")
av_ids = [f['properties']['id'] for f in P['features'] if f['properties']['name'] == 'Boulevard Manuel Ávila Camacho' and f['properties']['seccion'] == 'Lomas de Chapultepec']
av_ids += [848161368, 846059688]
for i in av_ids: G[i] = ('media', n_av)

def aplicar(props, conf, nota):
    prev = props.get('year_previo')
    if prev is None and props.get('year') != 1952: prev = props.get('year')
    antes = props.get('year')
    props['year'] = 1952; props['year_tipo'] = 'ya_existe'; props['conf'] = conf
    props['who'] = 'Por atribuir (ya está en la carta de 1952)'
    props['year_previo'] = prev
    props['fuente'] = FUENTE; props['nota'] = nota
n = 0; nz = 0
for f in P['features']:
    i = f['properties']['id']
    if i in G:
        aplicar(f['properties'], *G[i]); n += 1
        zf = zid.get('way/%d' % i)
        if zf is not None:
            zp = zf['properties']; prev = zp.get('year_previo') or zp.get('year')
            aplicar(zp, *G[i]); zp['year_previo'] = prev
            # zm no lleva 'seccion'
            nz += 1
assert n == len(G), (n, len(G))
# ---- los 3 tramos sin fecha ----
SIN = {
 654591559: "En la carta de 1952 el Boulevard sigue en este tramo con trazo discontinuo (el mismo que en el plano de 1929), sin camellón ni calzada continua; la parte oriente, cerca de la vía del Ferrocarril de Cuernavaca, ya es de trazo continuo y está fechada aparte. En la Guía Roji de 1955 no se distingue calle. Queda sin fecha. El año asignado antes (2008) no estaba comprobado.",
 867199954: "En la carta de 1952 el Boulevard sigue en este tramo con trazo discontinuo (el mismo que en el plano de 1929), sin camellón ni calzada continua; la parte oriente, cerca de la vía del Ferrocarril de Cuernavaca, ya es de trazo continuo y está fechada aparte. En la Guía Roji de 1955 no se distingue calle. Queda sin fecha. El año asignado antes (2008) no estaba comprobado.",
 1172321294: "En el plano de 1929 este tramo cae en zona de trazo discontinuo, que la leyenda del plano no explica. Mide 16 m, que a 1:25,000 son 0.6 mm: en la carta de 1952 y en la Guía Roji de 1955 no se puede distinguir una calle en ese punto. Queda sin fecha. El año asignado antes (1945) no estaba comprobado.",
}
FUENTE_SIN = "Plano de la Ciudad de México, Dirección del Catastro del DDF, 1929, 1:10,000, hoja NW (Universidad de Minnesota, p16022coll205:689); Plano de la Ciudad de México y delegaciones, Guía Roji, 1955, 1:40,000 (American Geographical Society Library, University of Wisconsin-Milwaukee, agdm:36706); " + FUENTE
for f in P['features']:
    i = f['properties']['id']
    if i in SIN:
        assert f['properties']['year'] is None
        f['properties']['nota'] = SIN[i]; f['properties']['fuente'] = FUENTE_SIN
        zf = zid.get('way/%d' % i)
        if zf is not None: zf['properties']['nota'] = SIN[i]; zf['properties']['fuente'] = FUENTE_SIN
json.dump(P, open('data/polanco_streets.geojson', 'w'), ensure_ascii=False)
json.dump(Z, open('data/zm_main_roads.geojson', 'w'), ensure_ascii=False)
print('polanco', n, 'zm', nz)
