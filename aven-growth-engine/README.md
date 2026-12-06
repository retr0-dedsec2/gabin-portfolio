# AVEN GROWTH ENGINE

Outil local d'automatisation Instagram pour **@aven.veyr**, basé sur
[`agent-browser`](https://www.npmjs.com/package/agent-browser) : il pilote **ton propre
navigateur Chrome**, avec une session persistante (tu te connectes une seule fois).

Le plan éditorial (7 jours × 3 Reels, textes à l'écran et descriptions) est dans
`plan.json`. Les résultats sont enregistrés dans `data/`.

> ⚠️ **Publication manuelle par défaut** : l'outil prépare tout, puis s'arrête avant le
> clic « Partager ». L'option `-Auto` publie sans confirmation — à n'utiliser que
> lorsque les formats et les contrôles qualité sont stabilisés, et sous ta
> responsabilité. Aucune réponse automatique n'est envoyée dans les DM.

## Prérequis

- `agent-browser` installé (`agent-browser 0.27.0` fonctionne) :
  ```powershell
  npm i -g agent-browser
  agent-browser install
  ```
- Pour générer les vidéos : `ffmpeg`, Python avec `Pillow` et `numpy`.
- Un compte Instagram professionnel auquel tu es connecté dans le navigateur
  (uniquement pour `login`, `publish`, `stats` et `dm`).
- PowerShell 7 (`pwsh`).

## Commandes

```powershell
.\aven.ps1 doctor                          # vérifie agent-browser + navigateur
.\aven.ps1 login                           # connexion (fenêtre visible), session sauvegardée
.\aven.ps1 plan                            # les 3 Reels du jour (calculés depuis startDate)
.\aven.ps1 plan -Day 3                     # plan d'un jour précis
.\aven.ps1 publish -Id d1r1                    # utilise videos\d1r1.mp4
.\aven.ps1 publish -Video "clip.mp4" -Id d1r1
.\aven.ps1 publish -Video "clip.mp4" -Caption "Ma légende..." -Auto
.\aven.ps1 stats                           # vues / likes / commentaires des derniers Reels
.\aven.ps1 dm                              # conversations contenant "SEEK" (lecture seule)
.\aven.ps1 schedule                        # attend 12h / 17h / 20h et guide la publication
```

## Générer les vidéos (sans connexion Instagram)

`tools/make_videos.py` crée **21 fichiers MP4 verticaux 1080×1920** directement depuis
`plan.json` : un mouvement de caméra lent sur une illustration originale, les textes du
plan incrustés en fondu, du grain de film et un vignettage. Tout est généré en local,
sans réseau, sans achat de crédits et sans vidéo tierce.

```powershell
python .\tools\make_videos.py --all        # les 21 Reels -> videos/
python .\tools\make_videos.py --day 1      # les 3 Reels du jour 1
python .\tools\make_videos.py --id d1r1    # un seul Reel
```

Chaque vidéo porte l'id du plan : `videos/d1r1.mp4`, `videos/d1r2.mp4`, …
`python .\tools\contact_sheet.py` crée `videos/contact-sheet.png` avec les 21 miniatures
pour vérifier rapidement l'ensemble. Pour voir un seul rendu : `--id d1r1 --keep-scenes`,
puis `ffmpeg -ss 1 -i videos\d1r1.mp4 -frames:v 1 preview.png`.

> Ce sont des **illustrations graphiques stylisées**, pas des images de Monaco, de
> Ferrari ou de yacht prises ailleurs. Elles sont libres de droits et cohérentes avec
> la direction artistique « old money / motivation ». Si tu filmes de vraies séquences,
> remplace simplement les MP4 dans `videos/` : le reste de l'outil ne change pas.

## Flux de travail quotidien

1. `.\aven.ps1 plan` — récupère les 3 concepts, les textes à afficher et les descriptions.
2. Prends les 3 MP4 générés dans `videos/` (ou tes propres clips filmés).
3. `.\aven.ps1 publish -Id <id>` (ou `-Video <clip>` pour un autre fichier) — l'outil :
   - ouvre le créateur de Reel dans Chrome,
   - téléverse la vidéo,
   - passe les étapes « Suivant »,
   - insère la légende du plan,
   - prend une capture dans `data/preview-publish.png`,
   - **s'arrête pour validation**, puis clique « Partager » après ton accord.
4. 24 h et 72 h après : `.\aven.ps1 stats` — historique dans `data/stats.json`,
   avec l'évolution des vues entre deux relevés.
5. `.\aven.ps1 dm` — repère les DM « SEEK » à traiter (aucune réponse n'est envoyée).

`.\aven.ps1 schedule` combine le plan et la publication : il attend chaque créneau
(12h, 17h, 20h), affiche le brief du Reel et te demande le chemin de la vidéo.

## Fichiers

| Fichier | Rôle |
|---|---|
| `aven.ps1` | CLI — toutes les commandes |
| `tools/make_videos.py` | génération locale des 21 MP4 depuis `plan.json` |
| `tools/contact_sheet.py` | planche-contacts des 21 vidéos |
| `videos/` | les Reels prêts à publier (`<id>.mp4`) |
| `plan.json` | 21 Reels (7 jours × 3), textes seconde par seconde, descriptions |
| `data/state.json` | cookies / session Instagram sauvegardés |
| `data/publications.json` | journal des publications (date, id, vidéo, légende) |
| `data/stats.json` | historique des statistiques par Reel |
| `data/*.png` | aperçus et captures de diagnostic |

## Limites et précautions

- L'interface web d'Instagram évolue : si un bouton change de nom, l'outil s'arrête
  avec une capture dans `data/debug-*.png`. Il faut alors ajuster les libellés dans
  `aven.ps1` (`Click-TextAny`, `Click-RoleAny`).
- Le nombre de vues n'est pas toujours exposé par l'interface web : si le champ est
  absent, `stats` le laisse vide. Les likes/commentaires et l'évolution restent exploitables.
- N'utilise que des vidéos que tu as filmées ou dont tu as les droits. Ne republie pas
  des clips pris sur Pinterest/Instagram sans autorisation.
- Les résultats (vues, abonnés, DM) dépendent du contenu et de l'algorithme : l'outil
  automatise l'exécution et la mesure, pas la viralité.
- Ne contourne aucune règle de la plateforme. Les créneaux et formats du plan sont des
  hypothèses à valider avec tes propres statistiques.

## Dépannage

```powershell
agent-browser close --all      # ferme les sessions et libère la mémoire
.\aven.ps1 doctor               # test rapide du navigateur
```

Si une commande reste bloquée au lancement d'une fenêtre visible, ferme toutes les
sessions (`agent-browser close --all`) puis relance la commande.
