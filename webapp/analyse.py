import pandas as pd


def heures_en_texte(h):
    minutes = int(round(h * 60))
    if minutes < 60:
        return f"{minutes} min"
    reste = minutes % 60
    return f"{minutes // 60} h" + (f" {reste:02d}" if reste else "")


def reperes(sorties):
    duree = (sorties["seance_fin"] - sorties["seance_debut"]).dt.total_seconds() / 3600
    q1, q3 = duree.quantile(0.25), duree.quantile(0.75)

    out = pd.DataFrame(index=sorties.index)
    out["duree"] = [heures_en_texte(h) for h in duree]
    out["duree_type"] = ["court" if h <= q1 else "long" if h >= q3 else "moyen" for h in duree]

    if "distance" in sorties.columns:
        out["plus_proche_que"] = ((1 - sorties["distance"].rank(pct=True)) * 100).round().astype(int)

    themes = sorties["qfap_tags"].fillna("").str.split(";").str[0].str.strip()
    frequence = themes.map(themes.value_counts(normalize=True) * 100).round().astype(int)
    out["theme"] = themes
    out["theme_pct"] = frequence
    return out
