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

Modifie dans `config.js` : `version`, `downloadUrl`, `sha256`, éventuellement `taille` et `dateSortie`. Rien d'autre.

La section « Version 1.1 » et la légende de la capture principale s'adaptent toutes seules : tant que `version` est inférieure à `1.1.0`, elles indiquent « en préparation » et rappellent la version téléchargeable ; dès que `version` vaut `1.1.0` ou plus, elles indiquent « disponible ».

## Avertissement Windows SmartScreen

L'installateur n'étant pas signé numériquement, Windows affichera « Windows a protégé votre ordinateur » à l'installation. Le site l'explique aux visiteurs. Seul un certificat de signature de code (payant) supprime cet avertissement.

## Captures d'écran

Les captures de `captures/` viennent de la vraie application, avec des données d'exemple (serveur, favoris, serveurs Discord). Pour les refaire après un changement d'interface, garde les mêmes noms de fichiers et une taille de 1800 × 1125 pixels (vignettes `-mini` : 480 × 300).

Chaque capture existe en deux versions : thème sombre (`accueil.webp`) et thème clair (`accueil-clair.webp`). Le site affiche celle qui correspond au thème choisi par le visiteur.

## Apparence du site

Le site reprend la direction artistique du navigateur : mêmes couleurs, mêmes polices, mêmes composants (cartes, boutons, badges SCP). Si tu modifies les couleurs de l'application (`pages/theme.css` dans le dépôt du navigateur), reporte-les en haut de `style.css`.

Comme dans le navigateur, le visiteur peut passer en thème clair ou sombre et choisir une couleur d'accent. Ce choix est enregistré dans son navigateur (stockage local) et n'est jamais envoyé à un serveur. C'est `theme.js` qui l'applique avant l'affichage de la page, pour éviter un clignement.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `index.html` | Page principale : présentation, nouveautés de la 1.1, installation, FAQ |
| `mentions.html` | Mentions légales et licences |
| `404.html` | Page d'erreur |
| `config.js` | **Le seul fichier à modifier à chaque version** |
| `style.css`, `script.js` | Mise en forme et comportement |
| `theme.js` | Thème clair ou sombre et couleur d'accent choisis par le visiteur |
| `logo.svg`, `favicon.svg` | Logo |
| `captures/` | Captures d'écran du navigateur (WebP) et image d'aperçu pour les réseaux sociaux |
| `polices/` | Polices Inter et JetBrains Mono, hébergées sur le site (licence SIL OFL) |
| `netlify.toml` | En-têtes de sécurité (CSP, etc.) |
| `robots.txt` | Autorise l'indexation |

## Dépôts du projet

| Dépôt | Contenu |
|---|---|
| `proget-anomaly-pour-terminal` | Code source du navigateur (privé) |
| [`anomaly-releases`](https://github.com/Lucas66555/anomaly-releases) | Installateurs Windows publiés |
| `site-web-Anomaly` (celui-ci) | Ce site, en ligne sur https://navigateuranomaly.netlify.app |
