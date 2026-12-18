"""Core of ARA 1490 Astronomy Glossary: trilingual EN/PT/ES term deck."""
import random
import unicodedata
from collections import Counter

LANGS = ("en", "pt", "es")
CATEGORIES = ("stars", "planets", "galaxies", "observation", "motion")
DATE = "2026-12-18"

# id, category, level, (en term, en def), (pt term, pt def), (es term, es def)
_RAW = [
    ("star", "stars", 1, ("Star", "A luminous sphere of plasma held together by its own gravity, shining by nuclear fusion in its core."),
     ("Estrela", "Esfera luminosa de plasma mantida pela própria gravidade, que brilha pela fusão nuclear em seu núcleo."),
     ("Estrella", "Esfera luminosa de plasma mantenida por su propia gravedad, que brilla por la fusión nuclear en su núcleo.")),
    ("supernova", "stars", 2, ("Supernova", "The explosive death of a massive star, briefly outshining a whole galaxy."),
     ("Supernova", "Morte explosiva de uma estrela massiva, que por instantes brilha mais que uma galáxia inteira."),
     ("Supernova", "Muerte explosiva de una estrella masiva, que por instantes brilla más que una galaxia entera.")),
    ("black-hole", "stars", 2, ("Black hole", "A region where gravity is so strong that not even light can escape past its event horizon."),
     ("Buraco negro", "Região onde a gravidade é tão forte que nem a luz escapa além do horizonte de eventos."),
     ("Agujero negro", "Región donde la gravedad es tan fuerte que ni la luz escapa más allá del horizonte de sucesos.")),
    ("red-giant", "stars", 2, ("Red giant", "A late stage of a star that has swollen and cooled, glowing red as it fuses helium."),
     ("Gigante vermelha", "Fase tardia de uma estrela que inchou e esfriou, brilhando vermelha ao fundir hélio."),
     ("Gigante roja", "Fase tardía de una estrella que se hinchó y enfrió, brillando roja al fusionar helio.")),
    ("white-dwarf", "stars", 3, ("White dwarf", "The dense, Earth-sized remnant core left after a Sun-like star sheds its outer layers."),
     ("Anã branca", "Núcleo remanescente denso, do tamanho da Terra, deixado quando uma estrela como o Sol perde suas camadas externas."),
     ("Enana blanca", "Núcleo remanente denso, del tamaño de la Tierra, que queda cuando una estrella como el Sol pierde sus capas externas.")),
    ("pulsar", "stars", 3, ("Pulsar", "A rapidly rotating neutron star that sweeps beams of radio waves past Earth like a lighthouse."),
     ("Pulsar", "Estrela de nêutrons em rotação rápida que varre feixes de ondas de rádio pela Terra como um farol."),
     ("Púlsar", "Estrella de neutrones en rotación rápida que barre haces de ondas de radio sobre la Tierra como un faro.")),
    ("exoplanet", "planets", 1, ("Exoplanet", "A planet orbiting a star other than the Sun."),
     ("Exoplaneta", "Planeta que orbita uma estrela diferente do Sol."),
     ("Exoplaneta", "Planeta que orbita una estrella distinta del Sol.")),
    ("asteroid", "planets", 1, ("Asteroid", "A rocky small body orbiting the Sun, most of them between Mars and Jupiter."),
     ("Asteroide", "Pequeno corpo rochoso que orbita o Sol, a maioria entre Marte e Júpiter."),
     ("Asteroide", "Pequeño cuerpo rocoso que orbita el Sol, la mayoría entre Marte y Júpiter.")),
    ("comet", "planets", 1, ("Comet", "An icy body that grows a glowing coma and tail when it approaches the Sun."),
     ("Cometa", "Corpo gelado que desenvolve coma e cauda brilhantes ao se aproximar do Sol."),
     ("Cometa", "Cuerpo helado que desarrolla una coma y una cola brillantes al acercarse al Sol.")),
    ("galaxy", "galaxies", 1, ("Galaxy", "A vast system of stars, gas and dust bound by gravity, such as the Milky Way."),
     ("Galáxia", "Sistema imenso de estrelas, gás e poeira ligado pela gravidade, como a Via Láctea."),
     ("Galaxia", "Sistema inmenso de estrellas, gas y polvo ligado por la gravedad, como la Vía Láctea.")),
    ("milky-way", "galaxies", 1, ("Milky Way", "Our home galaxy, a barred spiral whose disk we see as a pale band across the night sky."),
     ("Via Láctea", "Nossa galáxia, uma espiral barrada cujo disco vemos como uma faixa pálida no céu noturno."),
     ("Vía Láctea", "Nuestra galaxia, una espiral barrada cuyo disco vemos como una franja pálida en el cielo nocturno.")),
    ("quasar", "galaxies", 3, ("Quasar", "The brilliant core of a distant galaxy, powered by gas falling into a supermassive black hole."),
     ("Quasar", "Núcleo brilhante de uma galáxia distante, alimentado por gás caindo num buraco negro supermassivo."),
     ("Cuásar", "Núcleo brillante de una galaxia distante, alimentado por gas que cae en un agujero negro supermasivo.")),
    ("dark-matter", "galaxies", 3, ("Dark matter", "Invisible matter inferred from its gravity, making up most of the mass of galaxies."),
     ("Matéria escura", "Matéria invisível inferida pela sua gravidade, que compõe a maior parte da massa das galáxias."),
     ("Materia oscura", "Materia invisible inferida por su gravedad, que compone la mayor parte de la masa de las galaxias.")),
    ("redshift", "galaxies", 2, ("Redshift", "The stretching of light to longer, redder wavelengths as its source recedes from us."),
     ("Desvio para o vermelho", "Alongamento da luz para comprimentos de onda mais longos e vermelhos quando a fonte se afasta de nós."),
     ("Corrimiento al rojo", "Estiramiento de la luz hacia longitudes de onda más largas y rojas cuando la fuente se aleja de nosotros.")),
    ("constellation", "observation", 1, ("Constellation", "A named region of the sky and the pattern of stars traditionally drawn inside it."),
     ("Constelação", "Região nomeada do céu e o desenho de estrelas tradicionalmente traçado dentro dela."),
     ("Constelación", "Región nombrada del cielo y el dibujo de estrellas tradicionalmente trazado dentro de ella.")),
    ("telescope", "observation", 1, ("Telescope", "An instrument that collects light with lenses or mirrors to magnify distant objects."),
     ("Telescópio", "Instrumento que coleta luz com lentes ou espelhos para ampliar objetos distantes."),
     ("Telescopio", "Instrumento que recoge luz con lentes o espejos para ampliar objetos distantes.")),
    ("light-year", "observation", 1, ("Light-year", "The distance light travels in one year, about 9.46 trillion kilometres."),
     ("Ano-luz", "Distância que a luz percorre em um ano, cerca de 9,46 trilhões de quilômetros."),
     ("Año luz", "Distancia que la luz recorre en un año, unos 9,46 billones de kilómetros.")),
    ("meteor", "observation", 1, ("Meteor", "The streak of light made by a small particle burning up in Earth's atmosphere."),
     ("Meteoro", "Rastro de luz produzido por uma pequena partícula queimando na atmosfera da Terra."),
     ("Meteoro", "Estela de luz producida por una pequeña partícula quemándose en la atmósfera de la Tierra.")),
    ("magnitude", "observation", 2, ("Magnitude", "A logarithmic scale of brightness: lower numbers mean brighter objects."),
     ("Magnitude", "Escala logarítmica de brilho: números menores indicam objetos mais brilhantes."),
     ("Magnitud", "Escala logarítmica de brillo: los números menores indican objetos más brillantes.")),
    ("zenith", "observation", 2, ("Zenith", "The point of the sky directly overhead an observer."),
     ("Zênite", "Ponto do céu diretamente acima da cabeça do observador."),
     ("Cenit", "Punto del cielo directamente sobre la cabeza del observador.")),
    ("orbit", "motion", 1, ("Orbit", "The curved path a body follows around another under gravity."),
     ("Órbita", "Trajetória curva que um corpo segue ao redor de outro sob a gravidade."),
     ("Órbita", "Trayectoria curva que un cuerpo sigue alrededor de otro bajo la gravedad.")),
    ("eclipse", "motion", 1, ("Eclipse", "The shadowing of one body by another, as when the Moon covers the Sun."),
     ("Eclipse", "Sombreamento de um corpo por outro, como quando a Lua cobre o Sol."),
     ("Eclipse", "Oscurecimiento de un cuerpo por otro, como cuando la Luna cubre el Sol.")),
    ("perihelion", "motion", 2, ("Perihelion", "The point of an orbit closest to the Sun."),
     ("Periélio", "Ponto da órbita mais próximo do Sol."),
     ("Perihelio", "Punto de la órbita más cercano al Sol.")),
    ("solstice", "motion", 2, ("Solstice", "The moment when the Sun reaches its greatest declination, marking the longest or shortest day."),
     ("Solstício", "Momento em que o Sol atinge sua maior declinação, marcando o dia mais longo ou mais curto."),
     ("Solsticio", "Momento en que el Sol alcanza su mayor declinación, marcando el día más largo o más corto.")),
    ("lunar-phase", "motion", 1, ("Lunar phase", "The changing sunlit shape of the Moon as seen from Earth over its monthly cycle."),
     ("Fase lunar", "Forma iluminada mutável da Lua vista da Terra ao longo do seu ciclo mensal."),
     ("Fase lunar", "Forma iluminada cambiante de la Luna vista desde la Tierra a lo largo de su ciclo mensual.")),
]


def demo_terms():
    return [
        {"id": i, "category": c, "level": lv,
         "en": {"term": en[0], "definition": en[1]},
         "pt": {"term": pt[0], "definition": pt[1]},
         "es": {"term": es[0], "definition": es[1]}}
        for (i, c, lv, en, pt, es) in _RAW
    ]


def validate_terms(terms):
    if not terms:
        raise ValueError("no terms")
    seen = set()
    for t in terms:
        if not t.get("id"):
            raise ValueError("term without id")
        if t["id"] in seen:
            raise ValueError(f"duplicate id: {t['id']}")
        seen.add(t["id"])
        if t.get("category") not in CATEGORIES:
            raise ValueError(f"unknown category: {t.get('category')}")
        for lang in LANGS:
            entry = t.get(lang) or {}
            if not entry.get("term") or not entry.get("definition"):
                raise ValueError(f"missing {lang} entry: {t['id']}")
    return terms


def _fold(text):
    return "".join(ch for ch in unicodedata.normalize("NFKD", str(text).lower())
                   if not unicodedata.combining(ch))


def search_terms(query="", lang="en", category=None, terms=None):
    if lang not in LANGS:
        raise ValueError(f"unknown lang: {lang}")
    if category is not None and category not in CATEGORIES:
        raise ValueError(f"unknown category: {category}")
    pool = validate_terms(terms if terms is not None else demo_terms())
    q = _fold(query).strip()
    out = []
    for t in pool:
        if category and t["category"] != category:
            continue
        if q:
            hay = " ".join(_fold(t[l]["term"] + " " + t[l]["definition"]) for l in LANGS)
            if q not in hay:
                continue
        out.append(t)
    return sorted(out, key=lambda t: _fold(t[lang]["term"]))


def deck(seed=1490, category=None, terms=None):
    """Deterministic flashcard deck order for a fixed seed."""
    cards = search_terms("", "en", category, terms)
    random.Random(seed).shuffle(cards)
    return cards


def stats(terms=None):
    pool = validate_terms(terms if terms is not None else demo_terms())
    by_cat = {c: 0 for c in CATEGORIES}
    by_cat.update(Counter(t["category"] for t in pool))
    return {"count": len(pool), "by_category": by_cat,
            "by_level": dict(sorted(Counter(t["level"] for t in pool).items())),
            "languages": list(LANGS)}


def analyze(request=None):
    request = request or {}
    lang = request.get("lang", "en")
    query = request.get("query", "")
    category = request.get("category")
    terms = request.get("terms")
    matches = search_terms(query, lang, category, terms)
    return {"agent": "ara1490", "date": DATE, "lang": lang, "query": query,
            "category": category, "count": len(matches), "terms": matches,
            "stats": stats(terms)}


def chart_svg(terms=None):
    s = stats(terms)
    labels = {"stars": "Stars", "planets": "Planets", "galaxies": "Galaxies",
               "observation": "Observation", "motion": "Motion"}
    max_n = max(s["by_category"].values()) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Glossary terms by category">',
           '<rect width="880" height="460" fill="#171106"/>',
           '<text x="40" y="52" font-family="monospace" font-size="24" font-weight="700" fill="#fef3c7">ARA 1490 — Terms by category</text>']
    for i, cat in enumerate(CATEGORIES):
        n = s["by_category"][cat]
        y = 96 + i * 66
        w = int(n / max_n * 520)
        out.append(f'<text x="40" y="{y + 24}" font-family="monospace" font-size="16" fill="#fde68a">{labels[cat]}</text>')
        out.append(f'<rect x="210" y="{y}" width="{w}" height="34" rx="17" fill="#f59e0b" opacity="0.9"/>')
        out.append(f'<text x="{226 + w}" y="{y + 24}" font-family="monospace" font-size="16" font-weight="700" fill="#fffbeb">{n}</text>')
    out.append(f'<text x="40" y="438" font-family="monospace" font-size="15" fill="#fcd34d">{s["count"]} terms · EN / PT / ES</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
