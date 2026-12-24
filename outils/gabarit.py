"""Gabarit commun des pages du site : en-tête, menu, pied de page et composants.

Chaque texte est écrit dans les deux langues, côte à côte : L('français', 'English').
Les pages elles-mêmes (leur contenu) sont dans generer.py.
"""
import os
import re

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://navigateuranomaly.netlify.app'
DEPOT = 'https://github.com/Lucas66555/anomaly-releases'
RELEASES = DEPOT + '/releases'
CONTACT = DEPOT + '/issues'
LANGUES = ('fr', 'en')
langue = 'fr'


def choisir_langue(code):
    global langue
    langue = code


def L(fr, en):
    return fr if langue == 'fr' else en


with open(os.path.join(RACINE, 'config.js'), encoding='utf-8') as f:
    VERSION = re.search(r'^\s*version:\s*"([^"]+)"', f.read(), re.M).group(1)


# --- Ce qui dépend de la version publiée (config.js) ---
# depuis('1.3.1') : affiché quand le site propose la 1.3.1 ou plus ; avant('1.3.1') : l'inverse.
# script.js refait ce calcul dans la page : changer config.js suffit donc à basculer le site.
def _numero(v):
    return [int(n) for n in v.split('.')]


def depuis(v):
    return f' data-depuis="{v}"' + ('' if _numero(VERSION) >= _numero(v) else ' hidden')


def avant(v):
    return f' data-avant="{v}"' + (' hidden' if _numero(VERSION) >= _numero(v) else '')


# --- Pages : (clé, adresses, nom, icône, description dans le menu) ---
ADRESSES = {
    'accueil': ('/', '/en/'),
    'fonctionnalites': ('/fonctionnalites/', '/en/features/'),
    'nouveautes': ('/nouveautes/', '/en/whats-new/'),
    'telecharger': ('/telecharger/', '/en/download/'),
    'faq': ('/faq/', '/en/faq/'),
    'feuille-de-route': ('/feuille-de-route/', '/en/roadmap/'),
    'confidentialite': ('/confidentialite/', '/en/privacy/'),
    'mentions': ('/mentions.html', '/en/legal.html'),
}
ICONES = {'accueil': 'i-accueil', 'fonctionnalites': 'i-blocs', 'nouveautes': 'i-nouvelle', 'telecharger': 'i-telechargement', 'faq': 'i-aide', 'feuille-de-route': 'i-route'}
MENU = list(ICONES)
NAV_ENTETE = ['fonctionnalites', 'nouveautes', 'feuille-de-route', 'faq']


def url(cle, code=None):
    return ADRESSES[cle][LANGUES.index(code or langue)]


def nom(cle):
    return {
        'accueil': L('Accueil', 'Home'),
        'fonctionnalites': L('Fonctionnalités', 'Features'),
        'nouveautes': L('Nouveautés', 'What’s new'),
        'telecharger': L('Télécharger', 'Download'),
        'faq': 'FAQ',
        'feuille-de-route': L('Feuille de route', 'Roadmap'),
        'confidentialite': L('Confidentialité', 'Privacy'),
        'mentions': L('Mentions légales', 'Legal notice'),
    }[cle]


def description_menu(cle):
    return {
        'accueil': L('Présentation d’Anomaly', 'Meet Anomaly'),
        'fonctionnalites': L('Tout ce qu’Anomaly sait faire', 'Everything Anomaly can do'),
        'nouveautes': L('La version 1.3 et l’historique', 'Version 1.3 and past releases'),
        'telecharger': L('Installer Anomaly sur Windows', 'Install Anomaly on Windows'),
        'faq': L('Les questions fréquentes', 'Common questions'),
        'feuille-de-route': L('Ce qui est prévu ensuite', 'What’s coming next'),
    }[cle]


# --- Petits composants ---
def ic(ident, cls='ic'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="/icones.svg#{ident}"/></svg>'


LOGO = ic('logo', 'logo')


def lien_externe(adresse, texte, cls=''):
    attr = f' class="{cls}"' if cls else ''
    return f'<a{attr} href="{adresse}" rel="noopener">{texte}{ic("i-externe", "ic mini")}</a>'


def bouton(cle, icone, texte, principal=False):
    return f'<a class="bouton{" principal" if principal else ""} grand" href="{url(cle)}">{ic(icone)}<span>{texte}</span></a>'


def capture(fichier, alt, mini=False, eager=False, ident=''):
    dossier = '/captures/' + ('' if langue == 'fr' else 'en/')
    suffixe = '-mini' if mini else ''
    sombre, clair = f'{dossier}{fichier}{suffixe}.webp', f'{dossier}{fichier}-clair{suffixe}.webp'
    taille = 'width="480" height="300"' if mini else 'width="1800" height="1125"'
    charge = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img{ident and f" id={chr(34)}{ident}{chr(34)}"} class="capture-theme" src="{sombre}" data-sombre="{sombre}" data-clair="{clair}" {taille} {charge} alt="{alt}">')


def boutons_theme():
    return f'''<div class="segments petits" role="group" aria-label="{L('Thème', 'Theme')}">
          <button type="button" class="segment" data-theme-choix="sombre">{ic('i-lune')}{L('Sombre', 'Dark')}</button>
          <button type="button" class="segment" data-theme-choix="clair">{ic('i-soleil')}{L('Clair', 'Light')}</button>
          <button type="button" class="segment" data-theme-choix="systeme">{ic('i-ecran')}{L('Système', 'System')}</button>
        </div>'''


def entete_section(icone, titre, texte, niveau='h2', cls=''):
    attr = f' class="{cls}"' if cls else ''
    return f'''<div class="entete-section">
          <span class="pastille-titre">{ic(icone)}</span>
          <div>
            <{niveau}{attr}>{titre}</{niveau}>
            <p class="sous-titre">{texte}</p>
          </div>
        </div>'''


def intertitre(texte):
    return f'<div class="titre-section"><h2 class="titre-section-texte">{texte}</h2></div>'


def carte_info(icone, titre, texte, attributs=''):
    return f'''          <article class="carte-info reveal"{attributs}>
            <span class="pastille">{ic(icone)}</span>
            <h3>{titre}</h3>
            <p>{texte}</p>
          </article>'''


def nouveaute(icone, titre, texte):
    return f'          <div class="nouveaute reveal"><span class="pastille">{ic(icone)}</span><div><h3>{titre}</h3><p>{texte}</p></div></div>'


def coches(points):
    lignes = []
    for p in points:
        attributs, texte = p if isinstance(p, tuple) else ('', p)
        lignes.append(f'              <li{attributs}>{ic("i-valider")}<span>{texte}</span></li>')
    return '<ul class="liste-coches">\n' + '\n'.join(lignes) + '\n            </ul>'


def suite(titre, texte, *boutons):
    return f'''    <section class="suite">
      <div class="conteneur">
        <div class="carte suite-carte">
          <div class="suite-texte">
            <p class="surtitre">{L('Et ensuite ?', 'What’s next?')}</p>
            <h2>{titre}</h2>
            <p>{texte}</p>
          </div>
          <div class="suite-actions">{''.join(boutons)}</div>
        </div>
      </div>
    </section>'''


def tete_page(cle, titre, sous_titre, icone, etroit=False):
    return f'''    <section class="tete-page">
      <div class="fond-decor" aria-hidden="true"></div>
      <div class="conteneur{' etroit' if etroit else ''}">
        <nav class="fil" aria-label="{L('Fil d’Ariane', 'Breadcrumb')}"><ol><li><a href="{url('accueil')}">{nom('accueil')}</a></li><li aria-current="page">{nom(cle)}</li></ol></nav>
        {entete_section(icone, titre, sous_titre, 'h1', 'titre-page')}
      </div>
    </section>'''


def carte_statut():
    return f'''<div class="carte statut">
          <div class="identite">
            <span class="pastille-statut">{ic('i-ecran')}</span>
            <div>
              <p class="nom">{L('Anomaly pour Windows', 'Anomaly for Windows')}</p>
              <p class="etat"><span class="point-statut en-ligne"></span>{L('Disponible · Windows 10 et 11', 'Available · Windows 10 and 11')}</p>
            </div>
          </div>
          <div class="mesures">
            <div class="mesure"><p class="libelle">Version</p><p class="valeur mono" data-version>{VERSION}</p></div>
            <div class="mesure" data-size-wrap hidden><p class="libelle">{L('Taille', 'Size')}</p><p class="valeur" data-size></p></div>
            <div class="mesure" data-date-wrap hidden><p class="libelle">{L('Sortie', 'Released')}</p><p class="valeur petite" data-date></p></div>
          </div>
          <a class="bouton principal grand" href="{url('telecharger')}" data-download>
            {ic('i-telechargement')}<span class="label">{nom('telecharger')}</span>
          </a>
        </div>
        <p class="note-os" id="note-os" hidden>{ic('i-info')}<span>{L('Anomaly est un logiciel pour ordinateur Windows : il ne s’installe pas sur ce système. Tu peux revenir sur cette page depuis ton PC.', 'Anomaly is software for Windows computers: it can’t be installed on this device. You can come back to this page from your PC.')}</span></p>
        <noscript><p class="note-os">{L('Active JavaScript pour afficher le lien de téléchargement.', 'Turn on JavaScript to show the download link.')}</p></noscript>'''


# --- En-tête, menu des petits écrans et pied de page ---
def _courant(cle, actif):
    return ' aria-current="page"' if cle == actif else ''


def entete(actif):
    autre = 'en' if langue == 'fr' else 'fr'
    nav = '\n'.join(f'        <a class="lien-nav" href="{url(c)}"{_courant(c, actif)}>{ic(ICONES[c])}<span>{nom(c)}</span></a>' for c in NAV_ENTETE)
    menu = '\n'.join(f'''        <li><a class="lien-menu" href="{url(c)}"{_courant(c, actif)}>
          <span class="pastille">{ic(ICONES[c])}</span>
          <span class="lien-menu-texte"><span class="lien-menu-titre">{nom(c)}</span><span class="lien-menu-desc">{description_menu(c)}</span></span>
          {ic('i-suivant', 'ic fleche')}
        </a></li>''' for c in MENU)
    langues = '\n'.join(
        f'          <a class="segment{" actif" if code == langue else ""}" href="{url(actif, code)}" lang="{code}" hreflang="{code}"{" aria-current=" + chr(34) + "true" + chr(34) if code == langue else ""}>{texte}</a>'
        for code, texte in (('fr', 'Français'), ('en', 'English')))
    return f'''  <a class="lien-evitement" href="#contenu">{L('Aller au contenu', 'Skip to content')}</a>

  <header class="entete">
    <div class="conteneur entete-interieur">
      <a class="marque" href="{url('accueil')}" aria-label="{L('Anomaly, page d’accueil', 'Anomaly, home page')}">{LOGO}<span>Anomaly</span></a>
      <nav class="nav" aria-label="{L('Navigation principale', 'Main navigation')}">
{nav}
      </nav>
      <div class="actions-entete">
        <a class="bouton-icone bouton-langue" href="{url(actif, autre)}" lang="{autre}" hreflang="{autre}" aria-label="{'Read this page in English' if autre == 'en' else 'Lire cette page en français'}" title="{'English' if autre == 'en' else 'Français'}">{autre.upper()}</a>
        <button type="button" class="bouton-icone js-seulement" id="bouton-theme" aria-label="{L('Changer de thème', 'Change theme')}" title="{L('Changer de thème', 'Change theme')}">
          {ic('i-soleil', 'ic si-sombre')}
          {ic('i-lune', 'ic si-clair')}
        </button>
        <a class="bouton principal bouton-entete" href="{url('telecharger')}"{_courant('telecharger', actif)} aria-label="{nom('telecharger')}">{ic('i-telechargement')}<span class="label">{nom('telecharger')}</span></a>
        <button type="button" class="bouton-icone bouton-menu" id="bouton-menu" aria-expanded="false" aria-controls="menu-mobile" aria-label="{L('Ouvrir le menu', 'Open the menu')}">
          {ic('i-menu', 'ic si-ferme')}
          {ic('i-fermer', 'ic si-ouvert')}
        </button>
      </div>
    </div>
  </header>

  <div class="menu-mobile" id="menu-mobile" hidden>
    <nav class="conteneur menu-interieur" aria-label="Menu">
      <ul class="liste-menu">
{menu}
      </ul>
      <div class="menu-pied">
        <div class="menu-reglage"><span>{L('Langue', 'Language')}</span>
        <div class="segments petits">
{langues}
        </div>
        </div>
        <div class="menu-reglage"><span>{L('Thème', 'Theme')}</span>
        {boutons_theme()}
        </div>
        <a class="bouton principal grand" href="{url('telecharger')}">{ic('i-telechargement')}<span>{L('Télécharger Anomaly', 'Download Anomaly')}</span></a>
      </div>
    </nav>
  </div>'''


def pied(actif):
    def liens(*cles):
        return ''.join(f'<li><a href="{url(c)}">{nom(c)}</a></li>' for c in cles)
    autre = 'en' if langue == 'fr' else 'fr'
    return f'''  <footer class="pied">
    <div class="conteneur pied-grille">
      <div class="pied-marque">
        <a class="marque" href="{url('accueil')}">{LOGO}<span>Anomaly</span></a>
        <p>{L('Le navigateur Windows des communautés RP et SCP. Projet indépendant, non affilié à la SCP Foundation.', 'The Windows browser for RP and SCP communities. Independent project, not affiliated with the SCP Foundation.')}</p>
      </div>
      <nav class="pied-colonne" aria-labelledby="pied-decouvrir">
        <p class="pied-titre" id="pied-decouvrir">{L('Découvrir', 'Discover')}</p>
        <ul>{liens('accueil', 'fonctionnalites', 'nouveautes', 'feuille-de-route')}</ul>
      </nav>
      <nav class="pied-colonne" aria-labelledby="pied-aide">
        <p class="pied-titre" id="pied-aide">{L('Aide', 'Help')}</p>
        <ul>{liens('telecharger')}<li><a href="{url('telecharger')}#verification">{L('Vérifier son fichier', 'Check your file')}</a></li>{liens('faq')}<li>{lien_externe(CONTACT, L('Signaler un problème', 'Report a problem'))}</li></ul>
      </nav>
      <nav class="pied-colonne" aria-labelledby="pied-projet">
        <p class="pied-titre" id="pied-projet">{L('Projet', 'Project')}</p>
        <ul><li>{lien_externe(RELEASES, L('Versions sur GitHub', 'Releases on GitHub'))}</li>{liens('confidentialite')}<li><a href="{url('mentions')}">{L('Mentions légales et licences', 'Legal notice and licenses')}</a></li><li><a href="{url(actif, autre)}" lang="{autre}" hreflang="{autre}">{'English version' if autre == 'en' else 'Version française'}</a></li></ul>
      </nav>
    </div>
    <div class="conteneur pied-bas">
      <p>© <span id="annee">2026</span> Anomaly</p>
      <p>{L('Dernière version :', 'Latest version:')} <span class="mono" data-version>{VERSION}</span></p>
    </div>
  </footer>

  <div class="notification" id="notification" role="status" aria-live="polite">{ic('i-valider')}<span></span></div>'''


# --- Écriture ---
def typographie(html):
    """En français, un « : » ou un « ? » ne doit jamais se retrouver seul en début de ligne."""
    if langue != 'fr':
        return html
    html = re.sub(r' ([:;!?»])', '\u00a0\\1', html)
    return html.replace('« ', '«\u00a0')


def tete(titre, description, cle, robots=None):
    liens = ''
    if cle:
        adresse = SITE + url(cle)
        alternatives = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="{SITE}{url(cle, langue_)}">' for code, langue_ in (('fr', 'fr'), ('en', 'en'), ('x-default', 'fr')))
        image = f'{SITE}/captures/{"" if langue == "fr" else "en/"}apercu-partage.jpg'
        liens = f'''<link rel="canonical" href="{adresse}">
{alternatives}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Anomaly">
<meta property="og:url" content="{adresse}">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{L('Page d’accueil du navigateur Anomaly', 'Home page of the Anomaly browser')}">
<meta property="og:locale" content="{L('fr_FR', 'en_US')}">
<meta property="og:locale:alternate" content="{L('en_US', 'fr_FR')}">
<meta name="twitter:card" content="summary_large_image">
'''
    return f'''<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
{f'<meta name="description" content="{description}">' + chr(10) if description else ''}{f'<meta name="robots" content="{robots}">' + chr(10) if robots else ''}<meta name="theme-color" content="#0e0f13">
{liens}<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preload" href="/polices/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script src="/theme.js"></script>
</head>'''


AVIS = '<!-- Page générée par outils/generer.py : modifie les textes là-bas, pas ici. -->'


def document(titre, description, cle, corps, robots=None, nu=False):
    interieur = corps if nu else f'''{entete(cle)}

  <main id="contenu">
{corps}
  </main>

{pied(cle)}

  <script src="/config.js"></script>
  <script src="/script.js"></script>'''
    return typographie(f'''<!DOCTYPE html>
{AVIS}
<html lang="{langue}">
{tete(titre, description, cle, robots)}
<body>
{interieur}
</body>
</html>
''')


def fichier(cle):
    chemin = url(cle).lstrip('/')
    return chemin + 'index.html' if chemin.endswith('/') or not chemin else chemin
