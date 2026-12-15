# Atlas CDMX 1911 a 2026

Prototipo de atlas histórico interactivo de la Ciudad de México.

- `index.html`: mapa (Leaflet + OpenStreetMap).
- `data/zm_main_roads.geojson`: 23,528 tramos de vialidad principal de la zona metropolitana, geometría de OpenStreetMap (ODbL), con año, tipo, quién y confianza cuando ya están fechados.
- `data/polanco_streets.geojson`: 1,086 tramos de Polanco y alrededores, fechados por sección de fraccionamiento (por verificar con planos). 27 tramos de calles Lago y de Miguel de Cervantes Saavedra llevan 1929 como fecha máxima comprobada: `year: 1929`, `year_tipo: ya_existe`, `fuente`, `nota`, `conf` y el año anterior en `year_previo`. En `zm_main_roads.geojson` son 6 tramos (Cervantes Saavedra, Lago Onega y Lago Alberto).

Publicar: subir esta carpeta a un repositorio de GitHub y activar Pages (Settings, Pages, Deploy from branch, main, root).

## Datos

- `data/mancha.geojson`: límite urbano de 1911 (trazado a mano sobre el plano de 1911 georreferenciado, 27.4 km², coincide con los 27 km² que da Unikel para 1910; aproximado a 100 o 200 m) y de 1990, 2000 y 2014 (Atlas of Urban Expansion 2016, NYU, Lincoln Institute, UN-Habitat), reproyectados a WGS84 y simplificados.

- `data/plano_1911.webp` y `.json`: Plano de la Ciudad de México de 1911 (Compañía Litográfica y Tipográfica), colección David Rumsey, georreferenciado con cuatro puntos de control (Zócalo, Castillo de Chapultepec, Columna de la Independencia, Alameda; error de 2 a 26 m) y reproyectado norte arriba con transparencia fuera del plano.
- `data/plano_1929_nw.webp`, `data/plano_1929_ne.webp` y `data/plano_1929.json`: hojas NW (Polanco, Tacuba, Lomas; IIIF `p16022coll205:689`) y NE (Centro, Guerrero, Peralvillo, Romero Rubio, Peñón; IIIF `p16022coll205:687`, copia de mayor resolución de `:691`) del Plano de la Ciudad de México de 1929, Dirección del Catastro del DDF, escala 1:10,000, University of Minnesota Libraries. Cada hoja va georreferenciada con thin plate spline, reproyectada norte arriba y transparente fuera del marco. NW: 13 puntos de control; error dejando fuera un punto y prediciéndolo con los demás de 4 a 66 m, mediana 23 m. NE: 16 puntos de control; de 10 a 87 m, mediana 21 m. Las dos hojas se empalman en su corte con 8 puntos de empalme: los cortes coinciden fila a fila (el Río Consulado, San Cosme, Reforma y el rótulo AMA|DO NERVO siguen de una hoja a la otra) y sin empalme quedaba una franja vacía de hasta 300 m en el norte; en el norte la hoja NE toma la posición de la NW y en el sur se usa el promedio de las dos. Para empalmar se quitó el punto Reforma con Insurgentes de la hoja NW: estaba a 45 px del corte y era el que más chocaba con la hoja NE (134 m). La Columna de la Independencia y el Castillo de Chapultepec ahora llevan coordenada con fuente (OSM del repositorio y latlong.net). No se usó transformación afín como en 1911 porque Lomas de Chapultepec está dibujada con otra escala y otro giro que el resto de la hoja NW. El JSON guarda los puntos de control (pixel de la imagen IIIF y coordenada), el método, el error y las hojas que faltan. En el mapa, una sola casilla con su opacidad enciende las dos hojas.
- `data/polanco_verificacion.csv`: tabla de trabajo para fechar Polanco calle por calle contra los planos de 1911, 1929, 1941 y 1952.

- `data/colonias.json`: 78 colonias, conjuntos y equipamientos con coordenada, año, tipo, quién, por qué y cronología local (texto del expediente del periodo; por contrastar con fuentes primarias).

## Pendientes

- Mancha urbana de 1930, 1950 y 1970: trazar sobre los planos de 1929, 1941 y 1952 cuando estén, igual que se hizo con el de 1911.
- Fechar el resto de las vías principales (10,182 de 23,528 al 14 dic 2026; lo que falta son sobre todo avenidas de municipios conurbados y nombres repetidos).
- Polanco: verificar fechas por calle contra los planos de 1941 y 1952 (Mapoteca Orozco y Berra; no accesible desde el entorno de Claude, hay que descargarlos a mano). Los de 1911 y 1929 (hojas NW y NE) ya están en el mapa. El de 1929 ya se revisó contra la tabla (14 dic 2026): 92 renglones de `polanco_verificacion.csv` (26 sí, 58 no, 8 parcial) marcados en `en_plano_1929`, con fuente y nota.
- Plano de 1929: georreferenciar las hojas SE (`p16022coll205:690`, con título, escala y leyenda) y SW (`:688`, guardada de cabeza), empalmadas con NW y NE. La hoja NW no tiene puntos de control al norponiente (Tacuba, Sotelo) ni en el borde poniente; la NE no tiene en el sureste (Balbuena, Puerto Central Aéreo) y solo dos al oriente (Gran Canal).
- Tramos que el 14 dic 2026 quedaron sin fecha (`year: null`, año anterior en `year_previo`, con `nota` y `fuente`) porque en el plano de 1929 caen en zona de trazo discontinuo, que la leyenda (hoja SE) no explica: Lago Neuchatel (el único tramo del archivo), Lago Zurich al norte de Cervantes Saavedra, Lago Onega entre el río San Joaquín y Lago Alberto y 8 tramos del Boulevard Miguel de Cervantes Saavedra al poniente de Lago Zurich. Hay que verlos en otro plano. El mapa los dibuja en gris como red sin fechar. Cerada Miguel de Cervantes no aparece en el plano de 1929 y conserva 1950, sin comprobar.
- En el plano de 1929 también aparecen rotuladas Lago Nyassa y Laguna de Mayrán; no se cambiaron.
- Mapa base propio dibujado con la red de OSM.
