<p align="center"><img src="assets/demo.gif" alt="ARA 1490 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1490 logo" width="120"></p>

# ARA 1490 — Glosario de Astronomía

**Gira la tarjeta: términos de astronomía en inglés, portugués y español — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1490/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1490 es un glosario trilingüe de astronomía en formato de mazo de tarjetas: 25 términos de estrellas, planetas, galaxias, observación y movimiento, cada uno con nombre y definición en EN, PT y ES. Gira la tarjeta principal para revelar la definición, recorre la cuadrícula, filtra por categoría o busca en cualquiera de los tres idiomas — acentos opcionales.

- Mazo de tarjetas con animación de giro, anterior/siguiente y barajar
- Búsqueda sin acentos en términos y definiciones en EN/PT/ES
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1490](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1490 demo
./bin/ara1490 demo --lang es
./bin/ara1490 deck
./bin/ara1490 glossary exemplo/busca.json
./bin/ara1490 grafico assets/grafico.svg
./bin/ara1490 serve   # http://127.0.0.1:14900
make check
```

## Demo determinista

```text
ARA 1490 — Glosario de Astronomía (demo, 2026-12-18)
- Agujero negro            [stars] Región donde la gravedad es tan fuerte que ni la luz escapa más allá del horizonte de sucesos.
- Año luz                  [observation] Distancia que la luz recorre en un año, unos 9,46 billones de kilómetros.
25 shown · 25 terms · stars 6 · planets 3 · galaxies 5 · observation 6 · motion 5 · EN/PT/ES
```

## Ejemplo de entrada

Mira [`exemplo/`](exemplo/) — búsqueda ficticia fija (`{"query": "estrela", "lang": "pt", "category": "stars"}`), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1490","porta":14900}` |
| GET | `/api/demo` | glosario trilingüe completo con estadísticas |
| POST | `/api/glossary` | búsqueda `{"query":"estrella","lang":"es","category":"stars"}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es un glosario de estudio con definiciones concisas, no es una autoridad oficial de nomenclatura. Para términos formales, consulta la Unión Astronómica Internacional.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
