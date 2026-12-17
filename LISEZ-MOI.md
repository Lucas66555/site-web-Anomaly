# Site de téléchargement d'Anomaly — guide de mise en ligne

Site statique (HTML/CSS/JS, aucune installation nécessaire). Tout le dossier se publie tel quel sur Netlify.

## Important : où mettre l'installateur

L'installateur Windows pèse typiquement plusieurs dizaines de Mo. La documentation de Netlify recommande des déploiements de moins de 50 Mo et signale que les fichiers de plus de 10 Mo peuvent bloquer un déploiement par glisser-déposer.
**N'ajoute donc pas le .exe dans ce dossier.** Héberge-le ailleurs (GitHub Releases, gratuit, convient bien) et mets son lien dans `config.js`.

Le fichier `.exe` se crée sur un PC Windows avec `creer-installateur.bat` (dépôt du navigateur), puis se publie dans le dépôt [anomaly-releases](https://github.com/Lucas66555/anomaly-releases).

## Étapes

1. **Crée l'installateur** : double-clique sur `creer-installateur.bat` dans le projet du navigateur. Le fichier `Anomaly-Setup-X.Y.Z.exe` apparaît dans le dossier `dist` (nom sans espaces, déjà réglé dans son `package.json`).

2. **Envoie-le sur GitHub Releases** : dans le dépôt [anomaly-releases](https://github.com/Lucas66555/anomaly-releases), *Releases → Draft a new release*, glisse le .exe dans la zone « Attach binaries », donne un tag (`vX.Y.Z`) et clique *Publish release*. Clic droit sur le fichier publié → copier l'adresse du lien.

3. **Colle le lien dans `config.js`** (champ `downloadUrl`). Tant qu'il est vide, le site affiche « Bientôt disponible » au lieu d'un bouton cassé.

4. **(Recommandé) Ajoute l'empreinte SHA-256.** GitHub l'affiche à côté du fichier sur la page de la release (`sha256:…`, ne garde que la partie après les deux-points). Sinon, dans un terminal Windows, dans le dossier du fichier :
   `certutil -hashfile Anomaly-Setup-X.Y.Z.exe SHA256`
   Colle la valeur dans `sha256`. Une section « Vérifier ton fichier » apparaît alors sur le site.

5. **Vérifie `mentions.html`** (informations d'éditeur).

6. **Publie sur Netlify** : va sur https://app.netlify.com/drop et glisse ce dossier (dézippé). Pour les mises à jour suivantes, modifie `config.js` puis redépose le dossier complet.

## À chaque nouvelle version

Modifie dans `config.js` : `version`, `downloadUrl`, `sha256`, éventuellement `taille` et `dateSortie`. Rien d'autre.

## Avertissement Windows SmartScreen

L'installateur n'étant pas signé numériquement, Windows affichera « Windows a protégé votre ordinateur » à l'installation. Le site l'explique aux visiteurs. Seul un certificat de signature de code (payant) supprime cet avertissement.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `index.html` | Page principale : présentation, installation, FAQ |
| `mentions.html` | Mentions légales et licences |
| `404.html` | Page d'erreur |
| `config.js` | **Le seul fichier à modifier à chaque version** |
| `style.css`, `script.js` | Mise en forme et comportement |
| `logo.svg`, `favicon.svg` | Logo |
| `netlify.toml` | En-têtes de sécurité (CSP, etc.) |
| `robots.txt` | Autorise l'indexation |

## Dépôts du projet

| Dépôt | Contenu |
|---|---|
| `proget-anomaly-pour-terminal` | Code source du navigateur (privé) |
| [`anomaly-releases`](https://github.com/Lucas66555/anomaly-releases) | Installateurs Windows publiés |
| `site-web-Anomaly` (celui-ci) | Ce site, en ligne sur https://navigateuranomaly.netlify.app |
