# Site de téléchargement d'Anomaly — guide de mise en ligne

Site statique (HTML/CSS/JS, aucune installation nécessaire). Tout le dossier se publie tel quel sur Netlify.

## Important : où mettre l'installateur

L'installateur Windows pèse typiquement plusieurs dizaines de Mo. La documentation de Netlify recommande des déploiements de moins de 50 Mo et signale que les fichiers de plus de 10 Mo peuvent bloquer un déploiement par glisser-déposer.
**N'ajoute donc pas le .exe dans ce dossier.** Héberge-le ailleurs (GitHub Releases, gratuit, convient bien) et mets son lien dans `config.js`.

Le fichier `.exe` se crée avec `creer-installateur.bat` sur un PC Windows, ou sur GitHub (dépôt du navigateur, onglet **Actions › Installateur Windows › Run workflow**). Il se publie ensuite dans le dépôt [anomaly-releases](https://github.com/Lucas66555/anomaly-releases).

## Étapes

1. **Crée l'installateur** : double-clique sur `creer-installateur.bat` dans le projet du navigateur (le fichier `Anomaly-Setup-X.Y.Z.exe` apparaît dans `dist`), ou lance le workflow « Installateur Windows » sur GitHub et récupère le fichier dans ses « Artifacts ».

2. **Envoie-le sur GitHub Releases** : dans le dépôt [anomaly-releases](https://github.com/Lucas66555/anomaly-releases), *Releases → Draft a new release*, glisse le .exe dans la zone « Attach binaries », donne un tag (`vX.Y.Z`) et clique *Publish release*. Clic droit sur le fichier publié → copier l'adresse du lien.

3. **Colle le lien dans `config.js`** (champ `downloadUrl`). Tant qu'il est vide, le site affiche « Bientôt disponible » au lieu d'un bouton cassé.

4. **(Recommandé) Ajoute l'empreinte SHA-256.** GitHub l'affiche à côté du fichier sur la page de la release (`sha256:…`, ne garde que la partie après les deux-points). Sinon, dans un terminal Windows, dans le dossier du fichier :
   `certutil -hashfile Anomaly-Setup-X.Y.Z.exe SHA256`
   Colle la valeur dans `sha256`. Une section « Vérifier ton fichier » apparaît alors sur le site.

5. **Vérifie `mentions.html`** (informations d'éditeur).

6. **Publie** : Netlify est relié à ce dépôt. Chaque modification fusionnée dans `main` est mise en ligne automatiquement en une minute environ.

## À chaque nouvelle version

Modifie dans `config.js` : `version`, `downloadUrl`, `sha256`, `taille` et `dateSortie` (au format année-mois-jour, par exemple `2026-12-18`). Toutes les pages, en français et en anglais, affichent alors la nouvelle version, le bon lien et la bonne empreinte.

Les textes qui annoncent une version s'adaptent tout seuls : tant que `version` est inférieure à `1.3.1`, la 1.3 est indiquée « En préparation » ; dès que `version` vaut `1.3.1` ou plus, elle est indiquée « Disponible » et rejoint l'historique. Les éléments concernés portent les attributs `data-avant="1.3.1"` et `data-depuis="1.3.1"`.

Pour présenter une version suivante, change les textes dans `outils/generer.py` (voir ci-dessous).

## Modifier les textes ou les pages

**Les pages HTML sont générées : ne les modifie pas à la main.** Les textes sont dans `outils/generer.py`, dans les deux langues côte à côte : `L('français', 'English')`. L'en-tête, le menu et le pied de page sont dans `outils/gabarit.py`.

```
python3 outils/generer.py              écrit toutes les pages et sitemap.xml
python3 outils/generer.py --verifier   dit si une page n'est plus à jour
```

Python 3 suffit, sans rien installer. Envoie ensuite sur GitHub les fichiers `outils/` et les pages générées.

## Avertissement de Windows

L'installateur n'est pas signé numériquement. Windows peut donc :

- afficher « Windows a protégé votre ordinateur » (SmartScreen) : on peut continuer par *Informations complémentaires* › *Exécuter quand même* ;
- le bloquer complètement si le **Contrôle intelligent des applications** de Windows 11 est actif : il n'y a pas de bouton pour continuer.

Le site l'explique aux visiteurs. La version Microsoft Store, signée par Microsoft, n'a pas ce problème : voir `boutique/LISEZ-MOI.md` dans le dépôt du navigateur.

## Captures d'écran

Les captures de `captures/` (en français) et `captures/en/` (en anglais) viennent de la vraie application, avec des données d'exemple. Pour les refaire après un changement d'interface, garde les mêmes noms de fichiers et une taille de 1800 × 1125 pixels (vignettes `-mini` : 480 × 300). `apercu-partage.jpg` (1200 × 630) est l'image affichée quand on partage un lien du site.

Chaque capture existe en deux versions : thème sombre (`accueil.webp`) et thème clair (`accueil-clair.webp`). Le site affiche celle qui correspond au thème choisi par le visiteur.

## Apparence du site

Le site reprend la direction artistique du navigateur : mêmes couleurs, mêmes polices, mêmes composants (cartes, boutons, badges SCP). Si tu modifies les couleurs de l'application (`pages/theme.css` dans le dépôt du navigateur), reporte-les en haut de `style.css`. Les variantes lisibles de chaque couleur d'accent (texte, bouton) sont dans `theme.js`.

Comme dans le navigateur, le visiteur peut passer en thème clair ou sombre et choisir une couleur d'accent. Ce choix est enregistré dans son navigateur (stockage local) et n'est jamais envoyé à un serveur. C'est `theme.js` qui l'applique avant l'affichage de la page, pour éviter un clignement.

## Les pages du site

Chaque sujet a sa page, dans son propre dossier (l'adresse se termine par `/`) :

| Français | Anglais | Contenu |
|---|---|---|
| `/` | `/en/` | Accueil : présentation, bouton de téléchargement, liens vers les autres pages |
| `/fonctionnalites/` | `/en/features/` | Ce que fait Anomaly, avec captures |
| `/nouveautes/` | `/en/whats-new/` | La version 1.3 et ses captures, rappel de la 1.2, essai des thèmes, historique des versions |
| `/telecharger/` | `/en/download/` | Téléchargement, installation en trois étapes, vérification du fichier |
| `/faq/` | `/en/faq/` | Questions fréquentes (chaque question a son ancre, par exemple `/faq/#telephone`) |
| `/feuille-de-route/` | `/en/roadmap/` | Ce qui est prévu et ce qui est déjà livré |
| `/confidentialite/` | `/en/privacy/` | Politique de confidentialité (demandée aussi par le Microsoft Store) |
| `/mentions.html` | `/en/legal.html` | Mentions légales et licences |

Les anciens liens de la page unique (`…/#faq`, `…/#installation`…) redirigent vers la bonne page, et `/download` mène à `/telecharger/`.

Le visiteur change de langue avec le bouton EN / FR de l'en-tête, ou dans le menu ☰ sur téléphone. Le site ne redirige jamais tout seul selon la langue.

Sur téléphone et tablette (moins de 960 pixels de large), le menu de l'en-tête est remplacé par un bouton ☰ qui ouvre la liste des pages.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `outils/` | **Les textes du site et le générateur des pages** |
| `index.html`, `mentions.html`, `404.html`, `en/` et les dossiers de pages | Les pages générées (voir ci-dessus) |
| `config.js` | **Le seul fichier à modifier à chaque version** |
| `style.css`, `script.js` | Mise en forme et comportement |
| `theme.js` | Thème clair ou sombre et couleur d'accent choisis par le visiteur, redirection des anciens liens |
| `icones.svg` | Toutes les icônes du site, partagées par les pages |
| `logo.svg`, `favicon.svg` | Logo |
| `captures/` | Captures d'écran du navigateur (WebP) et image d'aperçu pour les réseaux sociaux |
| `polices/` | Polices Inter et JetBrains Mono, hébergées sur le site (licence SIL OFL) |
| `netlify.toml` | En-têtes de sécurité (CSP, etc.) adresses courtes (`/download`), page d'erreur en anglais |
| `robots.txt`, `sitemap.xml` | Indexation par les moteurs de recherche |

## Dépôts du projet

| Dépôt | Contenu |
|---|---|
| `proget-anomaly-pour-terminal` | Code source du navigateur (privé) |
| [`anomaly-releases`](https://github.com/Lucas66555/anomaly-releases) | Installateurs Windows publiés |
| `site-web-Anomaly` (celui-ci) | Ce site, en ligne sur https://navigateuranomaly.netlify.app |
