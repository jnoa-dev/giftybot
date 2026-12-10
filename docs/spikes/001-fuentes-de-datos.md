
# Spike 001 · Fuentes de datos de precios

Fecha: 2026-12-10 · Alcance: tablets, Perú · Estado: ronda 1 completada

## Objetivo
Saber si Falabella y Sodimac permiten obtener precios y datos de producto de forma
técnicamente estable y razonablemente respetuosa, antes de construir el módulo de ingesta.

## Método
- Observación manual en el navegador (DevTools y código fuente).
- 5 peticiones `curl` en total (3 páginas de listado y 2 `robots.txt`), con
  `User-Agent: giftybot-spike/0.1`, sin reintentos ni bucles.
- Análisis del bloque `__NEXT_DATA__` con `scripts/spike_next_data.py`.

## Resultados

| | Falabella | Sodimac |
|---|---|---|
| HTTP con petición simple | 200 | 200 |
| Peso de la página | 1.9 a 2.2 MB | 3.3 MB |
| Bloque `__NEXT_DATA__` | Sí | Sí |
| Productos en la categoría | 2,519 | 1,834 |
| Paginación | `?page=N` (verificado en pág. 2) | No verificada |
| Vendidos por la propia tienda (muestra de 8) | 6 | 0 |

### robots.txt (grupo `*`)
- Sodimac: no menciona `/sodimac-pe/lista/` ni `/sodimac-pe/articulo/`. Veta, entre otros,
  `/buscar/`, `/browse/`, `/category/`, `/product/`, los parámetros `sortBy`, `searchTerm`,
  `Nrpp`, `No`, y los filtros `f.range`, `f.variant`, `f.availability`. Veta también `?exp=so_com`.
- Falabella: el primer grupo (`Disallow:` vacío) se verificó en vivo. Los vetos de carrito,
  cuenta, pago y pedidos provienen de una copia guardada del 2026-11-27. Publica 22 sitemaps.

### Estructura de datos
- Falabella y Sodimac devuelven el mismo esquema de `pageProps.results` y de `pagination`.
  Un solo adaptador, parametrizado por dominio y sitio, puede cubrir ambas.
- El listado no trae specs. La página de detalle de Sodimac trae 31 specs estructuradas con
  identificador estable (por ejemplo `2159_tamano_dela_pantalla`). **El detalle de Falabella
  aún no se ha verificado.**
- Los precios vienen como texto con coma de miles (`'1,499'`) en cuatro tipos:
  `normalPrice`, `internetPrice`, `eventPrice` y `cmrPrice` (precio con tarjeta de la tienda).
- No hay stock por sede en el listado. Solo etiquetas de despacho y filtros de retiro.

### Ruido observado
- Resultados patrocinados (`isSponsored`).
- Productos que no son tablets (e-readers, monitor táctil).
- Productos reacondicionados.
- Vendedores terceros (marketplace), con muchas marcas genéricas.
- El mismo producto de un tercero publicado en ambas tiendas con el mismo precio.

## Decisiones
1. Falabella es la fuente principal del MVP. Sodimac queda fuera (el adaptador compartido
   la soportaría).
2. Política de vendedor: lista explícita (la propia tienda, tiendas oficiales de marca y
   vendedores verificados), no "todo lo que aparezca".
3. Filtrar patrocinados, reacondicionados y no-tablets antes de guardar.
4. Precio recomendado: el menor entre `internetPrice`, `eventPrice` y `normalPrice`.
   `cmrPrice` se guarda aparte. **Falta verificar el significado de `eventPrice`.**
5. Refresco en dos niveles: listados a diario (precio y disponibilidad); detalle solo para
   productos nuevos (specs).
6. Reglas de conducta: respetar `robots.txt`, `User-Agent` identificable, pausa entre
   peticiones y sin evasión de protecciones. Si un sitio bloquea, se va por afiliados o acuerdo.

## Riesgos y pendientes
- **Términos y condiciones de ambas tiendas sin leer.** Condición previa a cualquier uso comercial.
- Las pruebas salieron desde una IP residencial. Repetir desde el entorno de despliegue.
- Volumen: un barrido completo de Falabella ronda los 100 MB (53 páginas).
- Pendiente: detalle de Falabella, web de Coolbox (sedes) y API de Mercado Libre.
