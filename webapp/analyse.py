import html
import re
import pandas as pd

NOMBRE = r"(\d+(?:[.,]\d+)?)"
UNITE = r"\s*(?:€|euros?)"


def montant(texte):
    if not isinstance(texte, str):
        return None
    t = html.unescape(re.sub(r"<[^>]+>", " ", texte)).replace("\xa0", " ")
    fourchette = re.search(NOMBRE + r"\s*(?:à|-|–)\s*" + NOMBRE + UNITE, t, flags=re.I)
    if fourchette:
        valeurs = [fourchette.group(1), fourchette.group(2)]
    else:
        valeurs = re.findall(NOMBRE + UNITE, t, flags=re.I)
    for v in valeurs:
        v = float(v.replace(",", "."))
        if v > 0:
            return v
    return None


def comparer(serie, plus, moins, minimum=5):
    s = serie.dropna()
    if len(s) < minimum:
        return pd.Series([None] * len(serie), index=serie.index)
    avant = serie.map(lambda x: (s < x).mean() * 100 if pd.notna(x) else None)
    apres = serie.map(lambda x: (s > x).mean() * 100 if pd.notna(x) else None)
    textes = []
    for a, b in zip(avant, apres):
        if a is None or pd.isna(a):
            textes.append(None)
        elif a >= b:
            textes.append(f"{plus} {round(a)} %")
        else:
            textes.append(f"{moins} {round(b)} %")
    return pd.Series(textes, index=serie.index)


def reperes(sorties):
    prix = sorties["price_detail"].map(montant).where(sorties["price_type"] == "payant")
    textes_prix = comparer(prix, "plus cher que", "moins cher que")

    textes_dist = pd.Series([None] * len(sorties), index=sorties.index)
    if "distance" in sorties.columns:
        textes_dist = comparer(sorties["distance"], "plus loin que", "plus proche que")

    out = pd.DataFrame({"prix": textes_prix, "distance": textes_dist})
    out["tags"] = [[t for t in (p, d) if isinstance(t, str)] for p, d in zip(out["prix"], out["distance"])]
    return out
