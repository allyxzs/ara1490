<p align="center"><img src="assets/demo.gif" alt="ARA 1490 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1490 logo" width="120"></p>

# ARA 1490 — Glossário de Astronomia

**Vire o cartão: termos de astronomia em inglês, português e espanhol — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1490/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1490 é um glossário trilíngue de astronomia em formato de baralho de cartões: 25 termos de estrelas, planetas, galáxias, observação e movimento, cada um com nome e definição em EN, PT e ES. Vire o cartão principal para revelar a definição, navegue pela grade, filtre por categoria ou busque em qualquer um dos três idiomas — acentos opcionais.

- Baralho de cartões com animação de virada, anterior/próximo e embaralhar
- Busca sem acentos em termos e definições em EN/PT/ES
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1490](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1490 demo
./bin/ara1490 demo --lang pt
./bin/ara1490 deck
./bin/ara1490 glossary exemplo/busca.json
./bin/ara1490 grafico assets/grafico.svg
./bin/ara1490 serve   # http://127.0.0.1:14900
make check
```

## Demo determinística

```text
ARA 1490 — Glossário de Astronomia (demo, 2026-12-18)
- Anã branca               [stars] Núcleo remanescente denso, do tamanho da Terra, deixado quando uma estrela como o Sol perde suas camadas externas.
- Ano-luz                  [observation] Distância que a luz percorre em um ano, cerca de 9,46 trilhões de quilômetros.
25 shown · 25 terms · stars 6 · planets 3 · galaxies 5 · observation 6 · motion 5 · EN/PT/ES
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — busca fictícia fixa (`{"query": "estrela", "lang": "pt", "category": "stars"}`), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1490","porta":14900}` |
| GET | `/api/demo` | glossário trilíngue completo com estatísticas |
| POST | `/api/glossary` | busca `{"query":"estrela","lang":"pt","category":"stars"}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É um glossário de estudo com definições concisas, não é autoridade oficial de nomenclatura. Para termos formais, consulte a União Astronômica Internacional.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
