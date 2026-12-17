# Que faire à Paris maintenant ?

Application web qui liste les événements de Paris (concerts, expositions, ateliers...) avec la météo, un itinéraire Google Maps et un lien de réservation. On peut chercher par jour, thème, prix, lieu et distance.

Chaque carte affiche aussi des repères statistiques, par exemple « moins cher que 70 % des sorties » ou « plus proche que 85 % », calculés sur les résultats de la recherche.

Données : [Que faire à Paris](https://opendata.paris.fr/) (open data de la Ville de Paris) et [Open-Meteo](https://open-meteo.com/).

## Organisation

| Dossier | Rôle | Langage |
|---|---|---|
| `data_collector` | télécharge les données avec curl (API) | bash |
| `data_integrator` | nettoie les données avec pandas, archive le fichier brut | Python |
| `webapp` | site web (Flask) ; `analyse.py` calcule les statistiques descriptives (rangs percentiles du prix et de la distance) affichées sur chaque carte | Python |
| `bin` | lance tout : mise à jour des données toutes les heures + site | bash |

## Analyse statistique

Pour chaque recherche, `webapp/analyse.py` situe chaque sortie par rapport aux autres :

- **prix** : le montant est lu dans le texte de tarif (ex. « Adulte : 14,50 € ») puis comparé aux autres sorties payantes → « plus cher que X % » ou « moins cher que X % ». Les sorties gratuites affichent la part de gratuit, un tarif sans montant affiche « tarif non précisé » ;
- **distance** : calculée à vol d'oiseau depuis le code postal saisi (ou le centre de Paris par défaut) → « plus proche que X % » ou « plus loin que X % ».

## Lancer l'application

Récupérer le projet :

    git clone https://github.com/ayaelfarfar/Application-paris-.git
    cd Application-paris-

Avec Docker (ou Podman) :

    bash deployer.sh          # puis ouvrir http://localhost:5000
    bash deployer.sh stop     # pour arrêter

Avec Podman sous WSL, si la page ne s'ouvre pas : `RESEAU=host bash deployer.sh`.

Sans Docker (Linux avec curl ; uv installe Python et les librairies) :

    bash lancer.sh            # puis ouvrir http://localhost:5000

Le premier démarrage télécharge les données (environ 30 secondes). Les logs sont dans `log/`, les anciens fichiers bruts dans `archived/raw/`.
