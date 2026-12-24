#!/usr/bin/env python3
"""Génère toutes les pages du site, en français et en anglais.

    python3 outils/generer.py              écrit les pages
    python3 outils/generer.py --verifier   vérifie seulement que les pages sont à jour

Les textes sont ici, dans les deux langues côte à côte : L('français', 'English').
L'en-tête, le menu, le pied de page et les composants sont dans gabarit.py.
"""
import os
import sys

import gabarit as g
from gabarit import L, avant, bouton, capture, carte_info, coches, depuis, entete_section, ic, intertitre, lien_externe, nom, nouveaute, suite, tete_page, url

V = '1.3.2'  # version que ces pages présentent comme la nouveauté
VERSIONS = [('1.2.0', '2026-12-18'), ('1.1.1', '2026-12-18'), ('1.0.0', '2026-11-17')]
MOIS = {'fr': ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'],
        'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}


def date(iso):
    a, m, j = iso.split('-')
    mois = MOIS[g.langue][int(m) - 1]
    return L(f'{int(j)} {mois} {a}', f'{mois} {int(j)}, {a}')


def alts():
    return {
        'accueil': L('Page d’accueil d’Anomaly : horloge, barre de recherche, deux serveurs RP avec leur nombre de joueurs et leur latence, et cartes d’informations.',
                     'Anomaly home page: clock, search bar, two RP servers with their player count and latency, and information cards.'),
        'base-scp': L('Base de données SCP : liste des fiches à gauche, fiche SCP-682 ouverte à droite.', 'SCP database: list of entries on the left, SCP-682 open on the right.'),
        'serveurs-rp': L('Page Serveurs RP : cartes de serveurs Discord avec pays, langue, catégorie et bouton Rejoindre.', 'RP servers page: Discord server cards with country, language, category and a Join button.'),
        'favoris': L('Page Favoris : pages enregistrées et dossiers, avec la barre de favoris en haut de la fenêtre.', 'Bookmarks page: saved pages and folders, with the bookmarks bar at the top of the window.'),
        'parametres': L('Paramètres, section Apparence : choix du thème, couleur d’accent et options de démarrage.', 'Settings, Appearance section: theme, accent color and startup options.'),
    }


# ---------- Accueil ----------
def accueil():
    def carte(cle, desc, image=None):
        img = f'''            <span class="carte-lien-image">{capture(image, '', mini=True)}</span>\n''' if image else ''
        return f'''          <a class="carte-lien{' large' if image else ''} reveal" href="{url(cle)}">
{img}            <span class="carte-lien-corps">
              <span class="pastille">{ic(g.ICONES[cle])}</span>
              <span class="carte-lien-texte"><span class="carte-lien-titre">{nom(cle)}</span><span class="carte-lien-desc">{desc}</span></span>
              {ic('i-suivant', 'ic fleche')}
            </span>
          </a>'''
    puces = [('i-globe', L('Moteur Chromium', 'Chromium engine')), ('i-cadenas', L('Sans compte, données sur ton PC', 'No account, data stays on your PC')),
             ('i-eclair', L('Gratuit, sans publicité ajoutée', 'Free, no added ads')), ('i-bouclier', L('Bloqueur de pubs et extensions Chrome', 'Ad blocker and Chrome extensions')),
             ('i-scp', L('Pensé pour le RP et le SCP', 'Made for RP and SCP'))]
    corps = f'''    <section class="hero">
      <div class="fond-decor" aria-hidden="true"></div>
      <div class="conteneur hero-texte">
        <p class="marque-hero">{g.LOGO}<span>Anomaly</span></p>
        <h1>{L('Le navigateur pensé pour les <span class="accent">communautés RP</span>', 'The browser made for <span class="accent">RP communities</span>')}</h1>
        <p class="chapeau">{L('Anomaly réunit tes serveurs RP, la base SCP, tes serveurs Discord et tes liens favoris dans une interface sombre et rapide, construite sur le moteur de Chrome.', 'Anomaly brings your RP servers, the SCP database, your Discord servers and your favorite links together in a dark, fast interface built on Chrome’s engine.')}</p>
        <ul class="puces" aria-label="{L('En bref', 'At a glance')}">
{chr(10).join(f'          <li class="puce">{ic(i)}{texte}</li>' for i, texte in puces)}
        </ul>
        {g.carte_statut()}
        <p class="aide lien-aide">{L('Première installation ?', 'First time?')} <a href="{url('telecharger')}">{L('Suis le guide en trois étapes', 'Follow the three-step guide')}</a>.</p>
      </div>

      <div class="conteneur large">
        <figure class="vitrine">
          <div class="fenetre">
            {capture('accueil', alts()['accueil'], eager=True)}
          </div>
          <figcaption>
            <span{avant(V)}>{L('Capture de la version 1.3, en préparation, avec des données d’exemple. La version téléchargeable aujourd’hui est la', 'Screenshot of version 1.3, coming soon, with sample data. The version you can download today is')} <span data-version>{g.VERSION}</span>.</span>
            <span{depuis(V)}>{L('Capture d’Anomaly 1.3, avec des données d’exemple.', 'Screenshot of Anomaly 1.3, with sample data.')}</span>
          </figcaption>
        </figure>
      </div>
    </section>

    <section class="section">
      <div class="conteneur">
        {entete_section('i-boussole', L('Découvrir Anomaly', 'Discover Anomaly'), L('Chaque sujet a sa page. Choisis par où commencer.', 'Every topic has its own page. Pick where to start.'))}
        <div class="grille-liens">
{carte('fonctionnalites', L('Serveurs RP, base SCP, annuaire Discord, extensions Chrome, bloqueur de pubs… tout ce qu’Anomaly sait faire.', 'RP servers, SCP database, Discord directory, Chrome extensions, ad blocker… everything Anomaly can do.'), 'base-scp')}
{carte('nouveautes', L('Ce qu’apporte la version 1.3 : mises à jour automatiques, favoris en dossiers, mots de passe et alertes de serveurs.', 'What version 1.3 brings: automatic updates, bookmark folders, passwords and server alerts.'), 'favoris')}
{carte('telecharger', L('L’installateur Windows, le guide en trois étapes et la vérification du fichier.', 'The Windows installer, the three-step guide and how to check the file.'))}
{carte('faq', L('Données, extensions, mots de passe, Netflix, mises à jour : les réponses.', 'Data, extensions, passwords, Netflix, updates: the answers.'))}
{carte('feuille-de-route', L('Ce qui est prévu pour les prochaines versions, et ce qui est déjà livré.', 'What is planned for the next versions, and what has already shipped.'))}
        </div>
      </div>
    </section>

    <section class="appel">
      <div class="fond-decor bas" aria-hidden="true"></div>
      <div class="conteneur appel-interieur">
        {ic('logo', 'logo grand')}
        <h2>{L('Prêt à essayer Anomaly ?', 'Ready to try Anomaly?')}</h2>
        <p>{L('Gratuit, pour Windows 10 et 11.', 'Free, for Windows 10 and 11.')}</p>
        <a class="bouton principal grand" href="{url('telecharger')}" data-download>{ic('i-telechargement')}<span class="label">{L('Télécharger Anomaly', 'Download Anomaly')}</span></a>
      </div>
    </section>'''
    return (L('Anomaly — le navigateur des communautés RP et SCP', 'Anomaly — the browser for RP and SCP communities'),
            L('Anomaly est un navigateur Windows gratuit basé sur Chromium, pensé pour les communautés RP : statut de tes serveurs, base SCP, annuaire de serveurs Discord, extensions Chrome et bloqueur de publicités.',
              'Anomaly is a free Windows browser based on Chromium, made for RP communities: server status, SCP database, Discord server directory, Chrome extensions and an ad blocker.'), corps)


# ---------- Nouveautés de la 1.3, reprises sur deux pages ----------
def cartes_13():
    return [
        ('i-recharger', L('Mises à jour automatiques', 'Automatic updates'), L('Anomaly télécharge la nouvelle version, vérifie son empreinte, puis l’installe quand tu le fermes. Tes données sont conservées.', 'Anomaly downloads the new version, checks its fingerprint, then installs it when you close the browser. Your data is kept.')),
        ('i-etoile', L('Favoris en dossiers', 'Bookmark folders'), L('Des dossiers, une barre sous la barre d’adresse, et l’import depuis Chrome, Edge, Opera, Brave, Vivaldi ou un fichier HTML.', 'Folders, a bar below the address bar, and import from Chrome, Edge, Opera, Brave, Vivaldi or an HTML file.')),
        ('i-cle', L('Mots de passe enregistrés', 'Saved passwords'), L('Anomaly propose de les retenir après une connexion réussie, les chiffre sur ton PC et les remplit seulement quand tu cliques sur la clé.', 'Anomaly offers to remember them after a successful sign-in, encrypts them on your PC and only fills them in when you click the key.')),
        ('i-recherche', L('Suggestions dans la barre d’adresse', 'Address bar suggestions'), L('Favoris, historique et onglets ouverts sont proposés pendant que tu tapes. Rien n’est envoyé sur Internet pour ça.', 'Bookmarks, history and open tabs show up as you type. Nothing is sent over the Internet for this.')),
        ('i-serveur', L('Plusieurs serveurs RP, avec alerte', 'Several RP servers, with alerts'), L('Suis jusqu’à 12 serveurs sur l’accueil. Une notification te prévient quand un serveur fermé ouvre.', 'Follow up to 12 servers on the home page. A notification tells you when a closed server opens.')),
        ('i-scp', L('Tes propres fiches SCP', 'Your own SCP entries'), L('Crée, modifie et supprime des fiches dans l’interface, avec leur auteur et le lien de la source.', 'Create, edit and delete entries in the interface, with their author and a link to the source.')),
        ('i-globe', L('Navigateur par défaut', 'Default browser'), L('Les liens de Discord, des e-mails et des autres applications peuvent s’ouvrir dans Anomaly.', 'Links from Discord, emails and other apps can open in Anomaly.')),
        ('i-lune', L('Onglets en veille', 'Sleeping tabs'), L('Un onglet inactif depuis 30 minutes libère sa mémoire. La page revient au même endroit quand tu l’ouvres.', 'A tab left inactive for 30 minutes frees its memory. The page comes back where you left it.')),
        ('i-oeil', L('Textes lisibles partout', 'Readable text everywhere'), L('Les contrastes sont suffisants dans les deux thèmes, quelle que soit ta couleur d’accent, et les onglets s’utilisent au clavier.', 'Contrast is sufficient in both themes, whatever your accent color, and tabs work with the keyboard.')),
    ]


def badge_etat():
    return f'<span class="badge euclid"{avant(V)}>{L("En préparation", "Coming soon")}</span>'


# ---------- Fonctionnalités ----------
def fonctionnalites():
    def vedette(icone, titre, texte, points, image, inverse=False, attributs=''):
        return f'''        <article class="vedette{' inverse' if inverse else ''}"{attributs}>
          <div class="vedette-texte">
            <span class="pastille">{ic(icone)}</span>
            <h2>{titre}</h2>
            <p>{texte}</p>
            {coches(points)}
          </div>
          <figure class="fenetre vedette-image">
            {capture(image, alts()[image])}
          </figure>
        </article>'''
    vedettes = [
        vedette('i-serveur', L('Tes serveurs RP en page d’accueil', 'Your RP servers on the home page'),
                L('La page d’accueil affiche l’état de ton serveur à partir d’une adresse d’API que tu renseignes toi-même, avec des cartes de liens vers le règlement, le wiki, la carte ou les factions.', 'The home page shows your server’s status from an API address you enter yourself, with link cards to the rules, the wiki, the map or the factions.'),
                [L('En ligne ou hors ligne, nombre de joueurs et jauge de remplissage', 'Online or offline, player count and capacity gauge'), L('Latence du serveur', 'Server latency'), L('Compatible avec les API Anomaly, FiveM et Minecraft', 'Works with Anomaly, FiveM and Minecraft APIs'),
                 (depuis(V), L('Jusqu’à 12 serveurs, avec une notification quand l’un d’eux ouvre', 'Up to 12 servers, with a notification when one of them opens'))], 'accueil'),
        vedette('i-scp', L('La base SCP, toujours sous la main', 'The SCP database, always at hand'), L('Retrouve une fiche en quelques touches, garde tes préférées et reviens sur celles que tu as consultées.', 'Find an entry in a few keystrokes, keep your favorites and go back to the ones you have read.'),
                [L('Recherche par numéro ou par mot-clé', 'Search by number or keyword'), L('Filtre par classe (Safe, Euclid, Keter…)', 'Filter by class (Safe, Euclid, Keter…)'), L('Favoris et historique des fiches consultées', 'Favorites and recently viewed entries'),
                 (avant(V), L('Quelques fiches d’exemple, à remplacer par tes propres données', 'A few sample entries, to be replaced with your own data')),
                 (depuis(V), L('Des fiches d’exemple, et les tiennes à créer, modifier, importer ou exporter', 'Sample entries, and your own to create, edit, import or export'))], 'base-scp', True),
        vedette('i-discussion', L('Un annuaire de serveurs Discord', 'A directory of Discord servers'), L('Range tes serveurs RP au même endroit et retrouve-les en un instant. L’annuaire est vide au départ : il est à toi.', 'Keep your RP servers in one place and find them in an instant. The directory starts empty: it is yours.'),
                [L('Pays, langue et catégorie pour chaque serveur', 'Country, language and category for each server'), L('Recherche, filtres et favoris', 'Search, filters and favorites'), L('Un bouton pour rejoindre le serveur', 'A button to join the server')], 'serveurs-rp'),
        vedette('i-etoile', L('Tes favoris, bien rangés', 'Your bookmarks, neatly sorted'), L('Range tes pages dans des dossiers et garde les plus utiles sous la barre d’adresse. Tu viens d’un autre navigateur ? Importe tes favoris en un clic.', 'Sort your pages into folders and keep the most useful ones below the address bar. Coming from another browser? Import your bookmarks in one click.'),
                [L('Dossiers et rangement par glisser-déposer', 'Folders and drag-and-drop sorting'), L('Import depuis Chrome, Edge, Opera, Brave et Vivaldi', 'Import from Chrome, Edge, Opera, Brave and Vivaldi'), L('Fichier HTML pour Firefox, Safari et les autres', 'HTML file for Firefox, Safari and others')], 'favoris', True, depuis(V)),
    ]
    et_aussi = [
        ('i-blocs', L('Extensions du Chrome Web Store', 'Chrome Web Store extensions'), L('Installe tes extensions depuis le Chrome Web Store, avec les permissions affichées avant l’installation. Leurs icônes sont à droite de la barre d’adresse, et elles se mettent à jour toutes seules.', 'Install your extensions from the Chrome Web Store, with their permissions shown before installing. Their icons sit to the right of the address bar, and they update on their own.')),
        ('i-bouclier', L('Bloqueur de publicités et de traqueurs', 'Ad and tracker blocker'), L('Activé par défaut. Le bouclier de la barre d’adresse compte ce qui est bloqué et autorise un site en un clic si quelque chose ne s’affiche plus.', 'On by default. The shield in the address bar counts what is blocked and allows a site in one click if something stops showing.')),
        ('i-masque', L('Navigation privée', 'Private browsing'), L('Une fenêtre violette, ouverte avec <kbd>Ctrl</kbd> <kbd>Maj</kbd> <kbd>N</kbd> : à la fermeture, rien n’est gardé, ni historique, ni cookies, ni session.', 'A purple window, opened with <kbd>Ctrl</kbd> <kbd>Shift</kbd> <kbd>N</kbd>: when you close it, nothing is kept, no history, no cookies, no session.')),
        ('i-journal', L('Actualités', 'News'), L('Les derniers articles de tes flux RSS ou Atom, dans la barre latérale. Trois flux de jeu vidéo au départ, et tu ajoutes ceux de ton serveur.', 'The latest stories from your RSS or Atom feeds, in the sidebar. Three gaming feeds to start with, and you add your server’s.')),
        ('i-manette', L('Brèche de confinement', 'Containment Breach'), L('Un mini-jeu original, jouable même sans Internet : referme les cellules avant que les anomalies s’échappent. Ton meilleur score est gardé.', 'An original mini-game you can play even without Internet: close the cells before the anomalies escape. Your best score is kept.')),
        ('i-globe', L('Français ou anglais', 'English or French'), L('Au choix dans les Paramètres. Par défaut, Anomaly suit la langue de Windows.', 'Your choice in Settings. By default, Anomaly follows the language of Windows.')),
        ('i-barre', L('Barre latérale personnalisable', 'Customizable sidebar'), L('Ajoute, modifie, supprime et réordonne tes raccourcis (Discord, wiki, forum, YouTube…), et réduis la barre quand tu veux plus de place.', 'Add, edit, remove and reorder your shortcuts (Discord, wiki, forum, YouTube…), and collapse the bar when you want more room.')),
        ('i-historique', L('Session restaurée', 'Session restored'), L('Tes onglets sont sauvegardés automatiquement et rouverts au prochain lancement, y compris les onglets épinglés et l’onglet actif.', 'Your tabs are saved automatically and reopened next time, including pinned tabs and the active one.')),
        ('i-cadenas', L('Autorisations des sites', 'Site permissions'), L('Caméra, micro, position, notifications : chaque site doit demander, et tu gères tes réponses dans les Paramètres.', 'Camera, microphone, location, notifications: every site has to ask, and you manage your answers in Settings.')),
        ('i-telechargement', L('Gestionnaire de téléchargements', 'Download manager'), L('Progression, vitesse, pause, reprise et nouvelle tentative, avec la liste gardée sur ton ordinateur.', 'Progress, speed, pause, resume and retry, with the list kept on your computer.')),
        ('i-goutte', L('Thèmes et couleur d’accent', 'Themes and accent color'), L('Sombre, clair ou selon Windows, et une couleur d’accent appliquée partout dans l’interface.', 'Dark, light or matching Windows, and an accent color applied across the interface.')),
        ('i-clavier', L('Raccourcis clavier', 'Keyboard shortcuts'), L('Les raccourcis habituels des navigateurs : <kbd>Ctrl</kbd> <kbd>T</kbd>, <kbd>Ctrl</kbd> <kbd>W</kbd>, <kbd>Ctrl</kbd> <kbd>Maj</kbd> <kbd>T</kbd> pour rouvrir un onglet fermé, <kbd>Ctrl</kbd> <kbd>F</kbd> pour chercher dans la page…', 'The usual browser shortcuts: <kbd>Ctrl</kbd> <kbd>T</kbd>, <kbd>Ctrl</kbd> <kbd>W</kbd>, <kbd>Ctrl</kbd> <kbd>Shift</kbd> <kbd>T</kbd> to reopen a closed tab, <kbd>Ctrl</kbd> <kbd>F</kbd> to search the page…')),
    ]
    lien_route = f'<a href="{url("feuille-de-route")}">{L("feuille de route", "roadmap")}</a>'
    corps = f'''{tete_page('fonctionnalites', nom('fonctionnalites'), L(f'Ce que fait Anomaly dans sa version actuelle (<span data-version>{g.VERSION}</span>)<span{avant(V)}>, et ce qu’ajoute la version 1.3, en préparation</span>. Ce qui n’existe pas encore est sur la {lien_route}.', f'What Anomaly does in its current version (<span data-version>{g.VERSION}</span>)<span{avant(V)}>, and what version 1.3 adds, coming soon</span>. What doesn’t exist yet is on the {lien_route}.'), 'i-blocs')}

    <section class="section">
      <div class="conteneur vedettes">
{chr(10).join(vedettes)}
      </div>
    </section>

    <section class="section section-alt">
      <div class="conteneur">
        {entete_section('i-nouvelle', L('Nouveau dans la 1.3', 'New in 1.3') + ' ' + badge_etat(), L('Moins de choses à faire à la main, et tes habitudes retrouvées.', 'Less to do by hand, and your habits right where you left them.'))}
        <div class="grille-cartes trois">
{chr(10).join(carte_info(*c) for c in cartes_13())}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="conteneur">
        {entete_section('i-blocs', L('Et aussi', 'And also'), L('Le reste de ce qu’on attend d’un navigateur, et quelques bonus.', 'Everything else you expect from a browser, and a few extras.'))}
        <div class="grille-cartes trois">
{chr(10).join(carte_info(*c) for c in et_aussi)}
        </div>
      </div>
    </section>

{suite(L('Découvre ce qui a changé avec la 1.3', 'See what changed in 1.3'), L('Mises à jour automatiques, favoris en dossiers, mots de passe, alertes de serveurs et onglets en veille.', 'Automatic updates, bookmark folders, passwords, server alerts and sleeping tabs.'),
       bouton('nouveautes', 'i-nouvelle', L('Voir les nouveautés', 'See what’s new'), True), bouton('telecharger', 'i-telechargement', nom('telecharger')))}'''
    return (f'{nom("fonctionnalites")} — Anomaly',
            L('Statut de tes serveurs RP, base de données SCP, annuaire de serveurs Discord, extensions Chrome, bloqueur de publicités, navigation privée, actualités : tout ce que fait Anomaly.', 'RP server status, SCP database, Discord server directory, Chrome extensions, ad blocker, private browsing, news: everything Anomaly does.'), corps)


# ---------- Nouveautés ----------
def nouveautes():
    resume = L('Mises à jour automatiques, favoris en dossiers, mots de passe, alertes de serveurs RP, onglets en veille et fiches SCP modifiables.', 'Automatic updates, bookmark folders, passwords, RP server alerts, sleeping tabs and editable SCP entries.')
    corrections = [
        L('Les pages sans couleur de fond restaient noires en thème sombre : elles sont lisibles.', 'Pages without a background color stayed black in the dark theme: they are now readable.'),
        L('Un texte tapé et non envoyé n’est plus perdu sans prévenir quand tu fermes un onglet ou Anomaly.', 'Text you typed but didn’t send is no longer lost without warning when you close a tab or Anomaly.'),
        L('Fermer Anomaly pendant un téléchargement demande confirmation.', 'Closing Anomaly during a download now asks for confirmation.'),
        L('Les fenêtres ouvertes par un site sans que tu cliques sont bloquées.', 'Windows a site opens without you clicking are blocked.'),
        L('Le partage d’écran et les sites protégés par mot de passe fonctionnent.', 'Screen sharing and password-protected sites work.'),
        L('Les sites pouvaient croire que tu avais refusé leurs notifications, ta caméra ou ta position sans t’avoir rien demandé : ils te posent maintenant la question.', 'Sites could believe you had refused notifications, camera or location without ever asking: they now ask you.'),
        L('Les outils de développement (F12) s’ouvrent dans la fenêtre, en français ; les questions et les listes suivent ton thème.', 'Developer tools (F12) open inside the window; dialogs and lists follow your theme.'),
        L('Les cookies sont chiffrés sur le disque, et un site ne peut plus reconnaître Anomaly à ses fichiers internes.', 'Cookies are encrypted on disk, and a site can no longer recognize Anomaly by its internal files.'),
        L('Le moteur passe à Chromium 156, avec ses corrections de sécurité.', 'The engine moves to Chromium 156, with its security fixes.'),
    ]
    a_savoir = [
        (avant(V), L('Cette version est prête, mais son installateur n’est pas encore publié.', 'This version is ready, but its installer isn’t published yet.')),
        L('Le passage à la 1.3 se fait à la main une dernière fois : télécharge-la et installe-la par-dessus. Les versions suivantes s’installeront toutes seules.', 'Moving to 1.3 is done by hand one last time: download it and install it over your current version. Later versions will install on their own.'),
        L('Les mots de passe sont chiffrés avec ta session Windows. Une personne qui utilise ta session ouverte peut les afficher : verrouille ton PC quand tu t’absentes.', 'Passwords are encrypted with your Windows session. Someone using your unlocked session can view them: lock your PC when you step away.'),
        L('Tout se règle : mises à jour automatiques, mise en veille, barre de favoris et enregistrement des mots de passe peuvent être désactivés dans les Paramètres.', 'Everything can be changed: automatic updates, sleeping tabs, the bookmarks bar and password saving can be turned off in Settings.'),
    ]
    v12 = [
        ('i-blocs', L('Extensions du Chrome Web Store', 'Chrome Web Store extensions'), L('Paramètres › Extensions › <em>Ouvrir le Chrome Web Store</em>, puis « Ajouter à Chrome ».', 'Settings › Extensions › <em>Open the Chrome Web Store</em>, then “Add to Chrome”.')),
        ('i-bouclier', L('Bloqueur de publicités et de traqueurs', 'Ad and tracker blocker'), L('Activé par défaut, avec un bouclier dans la barre d’adresse pour autoriser un site.', 'On by default, with a shield in the address bar to allow a site.')),
        ('i-journal', L('Actualités', 'News'), L('Les derniers articles de tes flux RSS ou Atom, dans la barre latérale.', 'The latest stories from your RSS or Atom feeds, in the sidebar.')),
        ('i-manette', L('Brèche de confinement', 'Containment Breach'), L('Un mini-jeu jouable même sans Internet, aussi à l’adresse <code>anomaly://jeu</code>.', 'A mini-game you can play even without Internet, also at <code>anomaly://jeu</code>.')),
        ('i-masque', L('Navigation privée', 'Private browsing'), L('<kbd>Ctrl</kbd> <kbd>Maj</kbd> <kbd>N</kbd> ou menu ⋮ : une fenêtre violette où rien n’est gardé.', '<kbd>Ctrl</kbd> <kbd>Shift</kbd> <kbd>N</kbd> or the ⋮ menu: a purple window where nothing is kept.')),
        ('i-globe', L('Interface en anglais', 'English interface'), L('Paramètres › Général › Langue. Le changement s’applique au redémarrage.', 'Settings › General › Language. The change applies after a restart.')),
    ]
    onglets = [('accueil', nom('accueil'), 'i-accueil'), ('base-scp', L('Base SCP', 'SCP database'), 'i-scp'), ('serveurs-rp', L('Serveurs RP', 'RP servers'), 'i-discussion'), ('favoris', L('Favoris', 'Bookmarks'), 'i-etoile'), ('parametres', L('Paramètres', 'Settings'), 'i-reglages')]
    dossier = '/captures/' + ('' if g.langue == 'fr' else 'en/')
    segments = '\n'.join(
        f'            <a class="segment{" actif" if i == 0 else ""}"{" aria-current=" + chr(34) + "true" + chr(34) if i == 0 else ""} href="{dossier}{f}.webp" data-sombre="{dossier}{f}.webp" data-clair="{dossier}{f}-clair.webp" data-alt="{alts()[f]}">{ic(icone)}<span>{texte}</span></a>'
        for i, (f, texte, icone) in enumerate(onglets))
    couleurs = [('rouge', '#e0263f', L('Rouge Anomaly', 'Anomaly red')), ('orange', '#f26b1d', 'Orange'), ('ambre', '#e5a50a', L('Ambre', 'Amber')), ('vert', '#2fbf71', L('Vert', 'Green')), ('turquoise', '#14b8c4', 'Turquoise'), ('bleu', '#3b82f6', L('Bleu', 'Blue')), ('violet', '#8b5cf6', L('Violet', 'Purple')), ('rose', '#ec4899', L('Rose', 'Pink'))]
    textes_versions = {
        '1.2.0': L('Extensions du Chrome Web Store, bloqueur de publicités et de traqueurs, actualités, mini-jeu Brèche de confinement, navigation privée et interface en anglais.', 'Chrome Web Store extensions, ad and tracker blocker, news, Containment Breach mini-game, private browsing and English interface.'),
        '1.1.1': L('Nouvelle interface, thèmes et couleur d’accent, barre d’adresse plus intelligente, autorisations des sites, raccourcis clavier, alerte de mise à jour, et plusieurs corrections de sécurité.', 'New interface, themes and accent color, smarter address bar, site permissions, keyboard shortcuts, update alert, and several security fixes.'),
        '1.0.0': L('Première version publique : tableau de bord du serveur RP, base SCP, annuaire de serveurs Discord, barre latérale personnalisable, session restaurée et extensions.', 'First public version: RP server dashboard, SCP database, Discord server directory, customizable sidebar, restored session and extensions.'),
    }
    actuelle = L('Actuelle', 'Current')
    notes = L('Notes de version', 'Release notes') + ('' if g.langue == 'fr' else ' (in French)')

    def version(numero, badge, moment, texte, attributs=''):
        return f'''          <li class="carte version"{attributs}>
            <div class="version-tete"><span class="numero-version">{numero}</span>{badge}{moment}</div>
            <p>{texte}</p>
            {lien_externe(f'{g.RELEASES}/tag/v{numero}', notes, 'lien-fleche')}
          </li>'''
    historique = [version(V, f'<span class="badge safe">{actuelle}</span>', '<time data-date></time>', resume, depuis(V))]
    for numero, iso in VERSIONS:
        badge = f'<span class="badge safe"{avant(V)}>{actuelle}</span>' if numero == '1.2.0' else ''
        historique.append(version(numero, badge, f'<time datetime="{iso}">{date(iso)}</time>', textes_versions[numero]))
    corps = f'''{tete_page('nouveautes', 'Anomaly 1.3 ' + badge_etat() + f'<span class="badge safe"{depuis(V)}>{L("Disponible", "Available")}</span>', resume + ' ' + L('Tes favoris, ton historique, ta session et tes réglages sont conservés.', 'Your bookmarks, history, session and settings are kept.'), 'i-nouvelle')}

    <section class="section">
      <div class="conteneur">
        {intertitre(L('Nouveau dans la 1.3', 'New in 1.3'))}
        <div class="grille-nouveautes">
{chr(10).join(nouveaute(*c) for c in cartes_13())}
        </div>

        <div class="deux-colonnes">
          <div class="carte corrections">
            <h3>{ic('i-bouclier')}{L('Corrections et sécurité', 'Fixes and security')}</h3>
            {coches(corrections)}
          </div>
          <div class="carte corrections">
            <h3>{ic('i-info')}{L('Bon à savoir', 'Good to know')}</h3>
            {coches(a_savoir)}
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="conteneur">
        {entete_section('i-ecran', L('Anomaly 1.3 en images', 'Anomaly 1.3 in pictures'), L('Captures réelles, avec des données d’exemple. Elles suivent le thème choisi sur ce site.', 'Real screenshots, with sample data. They follow the theme chosen on this site.'))}
        <div class="galerie">
          <div class="segments" role="group" aria-label="{L('Choisir une capture', 'Choose a screenshot')}">
{segments}
          </div>
          <figure class="fenetre galerie-grande">
            {capture('accueil', alts()['accueil'], ident='galerie-image')}
          </figure>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="conteneur">
        {entete_section('i-historique', L('Rappel : la version 1.2', 'Reminder: version 1.2'), L('Sortie le 18 décembre 2026, toujours là dans la 1.3.', 'Released on December 18, 2026, all still there in 1.3.'))}
        <div class="grille-nouveautes">
{chr(10).join(nouveaute(*c) for c in v12)}
        </div>
      </div>
    </section>

    <section class="section js-seulement section-essai">
      <div class="conteneur etroit">
        <div class="carte essai">
          <div class="essai-titre">
            <h2>{L('Essaie les thèmes ici', 'Try the themes here')}</h2>
            <p class="aide">{L('Ces deux réglages existent dans les Paramètres d’Anomaly, section Apparence. Ils s’appliquent aussi à ce site, et ton choix est gardé pour ta prochaine visite.', 'These two options exist in Anomaly’s Settings, Appearance section. They also apply to this site, and your choice is kept for your next visit.')}</p>
          </div>
          <div class="reglage">
            <div class="texte"><p class="titre-reglage">{L('Thème', 'Theme')}</p><p class="aide">{L('« Système » suit le réglage de ton appareil.', '“System” follows your device’s setting.')}</p></div>
            {g.boutons_theme()}
          </div>
          <div class="reglage">
            <div class="texte"><p class="titre-reglage">{L('Couleur d’accent', 'Accent color')}</p><p class="aide">{L('Boutons, onglet actif, liens.', 'Buttons, active tab, links.')}</p></div>
            <div class="nuancier" role="group" aria-label="{L('Couleur d’accent', 'Accent color')}">
{chr(10).join(f'              <button type="button" class="nuance n-{c}" data-accent="{hexa}" aria-label="{texte}"></button>' for c, hexa, texte in couleurs)}
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="conteneur etroit">
        {entete_section('i-historique', L('Historique des versions', 'Version history'), L(f'Toutes les versions restent téléchargeables sur <a href="{g.RELEASES}" rel="noopener">GitHub</a>.', f'Every version can still be downloaded from <a href="{g.RELEASES}" rel="noopener">GitHub</a>.'))}
        <ol class="historique">
{chr(10).join(historique)}
        </ol>
      </div>
    </section>

{suite(L('Installe la dernière version', 'Install the latest version'), L('Elle s’installe par-dessus l’ancienne : tes onglets, favoris, historique et réglages sont conservés.', 'It installs over the old one: your tabs, bookmarks, history and settings are kept.'),
       bouton('telecharger', 'i-telechargement', L('Télécharger Anomaly', 'Download Anomaly'), True), bouton('fonctionnalites', 'i-blocs', L('Toutes les fonctionnalités', 'All features')))}'''
    return (L('Nouveautés de la version 1.3 — Anomaly', 'What’s new in version 1.3 — Anomaly'),
            L('Anomaly 1.3 : mises à jour automatiques, favoris en dossiers, mots de passe, alertes de serveurs RP, onglets en veille, fiches SCP modifiables, et l’historique des versions.', 'Anomaly 1.3: automatic updates, bookmark folders, passwords, RP server alerts, sleeping tabs, editable SCP entries, and the version history.'), corps)


# ---------- Télécharger ----------
def mise_a_jour():
    return (f'<span{avant(V)}>' + L('Télécharge la nouvelle version et installe-la par-dessus l’ancienne : onglets, favoris, historique et réglages sont conservés. Anomaly te prévient au démarrage quand une version sort.', 'Download the new version and install it over the old one: tabs, bookmarks, history and settings are kept. Anomaly tells you at startup when a version comes out.') + '</span>'
            + f'<span{depuis(V)}>' + L('À partir de la 1.3, Anomaly se met à jour tout seul : la nouvelle version est téléchargée, vérifiée, puis installée quand tu le fermes. Tu as la 1.2 ou plus ancien ? Installe la 1.3 par-dessus, une dernière fois à la main : tes données sont conservées.', 'From 1.3 on, Anomaly updates on its own: the new version is downloaded, checked, then installed when you close the browser. On 1.2 or older? Install 1.3 over it, by hand one last time: your data is kept.') + '</span>')


def telecharger():
    etape = L('Étape', 'Step')
    corps = f'''{tete_page('telecharger', L('Télécharger Anomaly', 'Download Anomaly'), L('Gratuit, pour Windows 10 et 11 (64 bits).', 'Free, for Windows 10 and 11 (64-bit).'), 'i-telechargement')}

    <section class="section">
      <div class="conteneur">
        <div class="bloc-statut">
        {g.carte_statut()}
        </div>

        {intertitre(L('Installer en trois étapes', 'Install in three steps'))}
        <ol class="etapes">
          <li class="etape">
            <p class="numero-etape">{etape} 01</p>
            <h3>{L('Télécharge l’installateur', 'Download the installer')}</h3>
            <p>{L('Le fichier s’appelle <code>Anomaly-Setup</code> et se termine par <code>.exe</code>.', 'The file is called <code>Anomaly-Setup</code> and ends with <code>.exe</code>.')}</p>
            <a class="bouton principal" href="{url('telecharger')}" data-download>{ic('i-telechargement')}<span class="label">{L('Télécharger Anomaly', 'Download Anomaly')}</span></a>
          </li>
          <li class="etape">
            <p class="numero-etape">{etape} 02</p>
            <h3>{L('Lance-le', 'Run it')}</h3>
            <p>{L('Double-clique sur le fichier et suis l’assistant : tu peux choisir le dossier d’installation et créer un raccourci sur le Bureau. L’installation se fait pour ton compte utilisateur.', 'Double-click the file and follow the assistant: you can choose the installation folder and create a desktop shortcut. It installs for your user account.')}</p>
          </li>
          <li class="etape">
            <p class="numero-etape">{etape} 03</p>
            <h3>{L('Si Windows affiche un avertissement', 'If Windows shows a warning')}</h3>
            <p>{L('L’installateur n’est pas encore signé numériquement. Si tu vois « Windows a protégé votre ordinateur » et que le fichier vient de ce site, clique sur <strong>Informations complémentaires</strong>, puis sur <strong>Exécuter quand même</strong>.', 'The installer isn’t digitally signed yet. If you see “Windows protected your PC” and the file comes from this site, click <strong>More info</strong>, then <strong>Run anyway</strong>.')}</p>
            <p>{L(f'Si le message parle du <strong>Contrôle intelligent des applications</strong>, Windows 11 ne laisse pas installer Anomaly : <a href="{url("faq")}#avertissement">que faire ?</a>', f'If the message mentions <strong>Smart App Control</strong>, Windows 11 won’t let Anomaly install: <a href="{url("faq")}#avertissement">what can I do?</a>')}</p>
          </li>
        </ol>

        <div class="carte verification" id="verification" hidden>
          <div class="reglage">
            <div class="texte">
              <h2 class="titre-reglage">{ic('i-valider')}{L('Vérifier ton fichier (facultatif)', 'Check your file (optional)')}</h2>
              <p class="aide">{L('Compare l’empreinte SHA-256 de ton téléchargement avec celle-ci. Si elles diffèrent, ne lance pas le fichier.', 'Compare the SHA-256 fingerprint of your download with this one. If they differ, don’t run the file.')}</p>
            </div>
          </div>
          <div class="sha-ligne">
            <code id="sha-valeur"></code>
            <button type="button" class="bouton" id="sha-copier">{ic('i-copier')}<span>{L('Copier', 'Copy')}</span></button>
          </div>
          <p class="aide">{L('Sous Windows, ouvre un terminal dans ton dossier de téléchargements et tape :', 'On Windows, open a terminal in your Downloads folder and type:')} <code>certutil -hashfile Anomaly-Setup-<span data-version>{g.VERSION}</span>.exe SHA256</code></p>
        </div>

        <div class="grille-cartes trois grille-infos">
{carte_info('i-ecran', L('Configuration', 'Requirements'), L('Windows 10 ou 11, 64 bits. Le téléchargement pèse environ <span data-size>117 Mo</span>. Pas de version pour Mac, Linux ni téléphone pour l’instant.', 'Windows 10 or 11, 64-bit. The download is about <span data-size>117 MB</span>. No version for Mac, Linux or phones for now.'))}
{carte_info('i-recharger', L('Mettre à jour', 'Update'), mise_a_jour())}
{carte_info('i-fichier', L('Désinstaller', 'Uninstall'), L('Comme n’importe quel logiciel : Paramètres Windows → Applications → Anomaly → Désinstaller.', 'Like any other software: Windows Settings → Apps → Anomaly → Uninstall.'))}
        </div>
        <p class="aide toutes-versions">{L(f'Anciennes versions et notes de version sur <a href="{g.RELEASES}" rel="noopener">GitHub</a>.', f'Older versions and release notes on <a href="{g.RELEASES}" rel="noopener">GitHub</a>.')}</p>
      </div>
    </section>

{suite(L('Une question avant d’installer ?', 'A question before installing?'), L('Données, extensions, avertissement de Windows, Netflix : la FAQ répond aux questions les plus courantes.', 'Data, extensions, the Windows warning, Netflix: the FAQ answers the most common questions.'),
       bouton('faq', 'i-aide', L('Lire la FAQ', 'Read the FAQ'), True))}'''
    return (L('Télécharger Anomaly pour Windows — Anomaly', 'Download Anomaly for Windows — Anomaly'),
            L('Télécharge Anomaly, le navigateur gratuit des communautés RP et SCP, pour Windows 10 et 11 : installateur, guide en trois étapes et vérification du fichier.', 'Download Anomaly, the free browser for RP and SCP communities, for Windows 10 and 11: installer, three-step guide and file check.'), corps)


# ---------- FAQ ----------
def faq():
    def question(ident, q, r, attributs=''):
        return f'''          <details id="{ident}"{attributs}>
            <summary>{q}</summary>
            <p>{r}</p>
          </details>'''

    def groupe(titre, *questions):
        return f'''        {intertitre(titre)}
        <div class="carte faq">
{chr(10).join(question(*q) for q in questions)}
        </div>'''

    def a(cle, texte, ancre=''):
        return f'<a href="{url(cle)}{ancre}">{texte}</a>'
    general = groupe(
        L('Général', 'General'),
        ('gratuit', L('Anomaly est-il gratuit ?', 'Is Anomaly free?'), L('Oui. Anomaly est gratuit et n’ajoute aucune publicité : il en bloque même par défaut. Il n’y a ni compte à créer ni abonnement.', 'Yes. Anomaly is free and adds no advertising: it even blocks ads by default. There is no account to create and no subscription.')),
        ('scp-foundation', L('Anomaly est-il un produit officiel de la SCP Foundation ?', 'Is Anomaly an official SCP Foundation product?'),
         L(f'Non. Anomaly est un projet indépendant, sans lien avec la SCP Foundation ni avec ses auteurs. Les fiches SCP d’exemple résument des articles du SCP Wiki, publiés sous licence Creative Commons BY-SA 3.0 (voir les {a("mentions", "mentions légales")}).', f'No. Anomaly is an independent project with no link to the SCP Foundation or its authors. The sample SCP entries summarize articles from the SCP Wiki, published under the Creative Commons BY-SA 3.0 license (see the {a("mentions", "legal notice")}).')),
        ('donnees', L('Où sont stockées mes données ?', 'Where is my data stored?'), L('Favoris, historique, réglages et session restent sur ton ordinateur. Anomaly n’a ni compte utilisateur ni synchronisation en ligne. Les sites que tu visites, eux, fonctionnent comme dans n’importe quel navigateur. En navigation privée, rien n’est gardé à la fermeture de la fenêtre.' + f' Tout est détaillé dans la page {a("confidentialite", "Confidentialité")}.', 'Bookmarks, history, settings and session stay on your computer. Anomaly has no user account and no online sync. The sites you visit work as they do in any browser. In private browsing, nothing is kept once the window is closed.' + f' The {a("confidentialite", "Privacy")} page has all the details.')),
        ('contact', L('Comment signaler un problème ou proposer une idée ?', 'How do I report a problem or suggest an idea?'), L(f'Sur {lien_externe(g.CONTACT, "la page GitHub d’Anomaly")} : clique sur « New issue » et décris ce qui se passe, avec ta version de Windows et celle d’Anomaly (Paramètres › À propos). Il faut un compte GitHub, et ton message y sera public.', f'On {lien_externe(g.CONTACT, "Anomaly’s GitHub page")}: click “New issue” and describe what happens, with your Windows and Anomaly versions (Settings › About). You need a GitHub account, and your message will be public.')))
    installation = groupe(
        L('Installation et mises à jour', 'Installation and updates'),
        ('telephone', L('Puis-je installer Anomaly sur mon téléphone ?', 'Can I install Anomaly on my phone?'), L(f'Non. Anomaly est un logiciel pour ordinateur Windows. Tu peux découvrir le navigateur sur ce site depuis ton téléphone, puis le {a("telecharger", "télécharger")} plus tard depuis ton PC.', f'No. Anomaly is software for Windows computers. You can discover the browser on this site from your phone, then {a("telecharger", "download it")} later from your PC.')),
        ('mac-linux', L('Existe-t-il une version Mac ou Linux ?', 'Is there a Mac or Linux version?'), L(f'Pas pour l’instant : seul l’installateur Windows est proposé. Des installateurs pour macOS et Linux sont sur la {a("feuille-de-route", "feuille de route")}.', f'Not yet: only the Windows installer is available. Installers for macOS and Linux are on the {a("feuille-de-route", "roadmap")}.')),
        ('avertissement', L('Pourquoi Windows m’avertit-il au lancement de l’installateur ?', 'Why does Windows warn me when I run the installer?'),
         L(f'Parce que le fichier n’est pas signé numériquement. Ce n’est pas une preuve qu’il est dangereux, mais c’est une raison de ne le télécharger que depuis ce site, et de {a("telecharger", "comparer son empreinte SHA-256", "#verification")}.<br>Avec « Windows a protégé votre ordinateur », tu peux continuer par <em>Informations complémentaires</em> › <em>Exécuter quand même</em>. Avec le <strong>Contrôle intelligent des applications</strong> de Windows 11, il n’y a pas de bouton pour continuer : l’installation est impossible. Ne désactive pas cette protection pour Anomaly. Une version Microsoft Store, sans avertissement, est en préparation.',
           f'Because the file isn’t digitally signed. That doesn’t prove it is dangerous, but it is a reason to download it only from this site, and to {a("telecharger", "compare its SHA-256 fingerprint", "#verification")}.<br>With “Windows protected your PC”, you can continue with <em>More info</em> › <em>Run anyway</em>. With <strong>Smart App Control</strong> on Windows 11, there is no button to continue: the installation is not possible. Don’t turn that protection off for Anomaly. A Microsoft Store version, without any warning, is in preparation.')),
        ('mise-a-jour', L('Comment mettre Anomaly à jour ?', 'How do I update Anomaly?'), mise_a_jour() + f'<span{depuis(V)}>' + L(' Pour décider toi-même, désactive les mises à jour automatiques dans Paramètres › À propos.', ' To decide for yourself, turn automatic updates off in Settings › About.') + '</span>'),
        ('desinstaller', L('Comment le désinstaller ?', 'How do I uninstall it?'), L('Comme n’importe quel logiciel : Paramètres Windows → Applications → Anomaly → Désinstaller.', 'Like any other software: Windows Settings → Apps → Anomaly → Uninstall.')))
    utilisation = groupe(
        L('Utilisation', 'Using Anomaly'),
        ('importer', L('Puis-je récupérer les favoris de mon ancien navigateur ?', 'Can I bring my bookmarks from my old browser?'), L('Oui. Ouvre la page Favoris et clique sur « Importer » : Anomaly lit ceux de Chrome, Edge, Opera, Opera GX, Brave et Vivaldi. Pour Firefox, Safari ou un autre navigateur, exporte d’abord tes favoris dans un fichier HTML, puis choisis ce fichier. Les favoris déjà présents ne sont pas ajoutés deux fois.', 'Yes. Open the Bookmarks page and click “Import”: Anomaly reads those of Chrome, Edge, Opera, Opera GX, Brave and Vivaldi. For Firefox, Safari or another browser, first export your bookmarks to an HTML file, then choose that file. Bookmarks you already have aren’t added twice.'), depuis(V)),
        ('mots-de-passe', L('Mes mots de passe sont-ils en sécurité ?', 'Are my passwords safe?'), L('Ils restent sur ton ordinateur, chiffrés avec ta session Windows, et ne sont remplis que si tu cliques sur la clé, sur le site exact où tu les as enregistrés. En revanche, il n’y a pas de mot de passe principal : une personne qui utilise ta session Windows ouverte peut les afficher dans les Paramètres. Verrouille ton PC quand tu t’absentes, ou garde ton gestionnaire de mots de passe habituel en extension.', 'They stay on your computer, encrypted with your Windows session, and are only filled in when you click the key, on the exact site where you saved them. However, there is no master password: someone using your unlocked Windows session can view them in Settings. Lock your PC when you step away, or keep your usual password manager as an extension.'), depuis(V)),
        ('defaut', L('Comment faire d’Anomaly mon navigateur par défaut ?', 'How do I make Anomaly my default browser?'), L('Paramètres › Démarrage › <em>Choisir Anomaly</em>. Windows ouvre ses propres réglages et te demande de confirmer : aucun navigateur ne peut le faire à ta place.', 'Settings › On startup › <em>Choose Anomaly</em>. Windows opens its own settings and asks you to confirm: no browser can do it for you.'), depuis(V)),
        ('extensions', L('Mes extensions Chrome fonctionneront-elles ?', 'Will my Chrome extensions work?'), L('La plupart, oui. Ouvre Paramètres › Extensions › <em>Ouvrir le Chrome Web Store</em>, puis clique sur « Ajouter à Chrome ». Anomaly affiche les permissions demandées, place l’icône de l’extension à droite de la barre d’adresse et la met à jour tout seul. Les extensions qui dépendent de fonctions propres à Chrome (connexion au compte Google, synchronisation) peuvent ne fonctionner qu’en partie. Elles sont désactivées en navigation privée.', 'Most of them, yes. Open Settings › Extensions › <em>Open the Chrome Web Store</em>, then click “Add to Chrome”. Anomaly shows the permissions requested, puts the extension’s icon to the right of the address bar and keeps it up to date. Extensions that rely on Chrome-only features (Google account sign-in, sync) may only work in part. They are turned off in private browsing.')),
        ('bloqueur', L('Le bloqueur de publicités empêche un site de marcher : que faire ?', 'The ad blocker breaks a site: what can I do?'), L('Clique sur le bouclier, à droite dans la barre d’adresse, puis sur « Autoriser ce site » : le bloqueur ne s’applique plus sur ce site. Tu peux aussi le désactiver complètement dans Paramètres › Confidentialité, par exemple si tu utilises déjà uBlock Origin ou AdGuard.', 'Click the shield, on the right of the address bar, then “Allow this site”: the blocker no longer applies there. You can also turn it off completely in Settings › Privacy, for example if you already use uBlock Origin or AdGuard.')),
        ('prive', L('Comment ouvrir une fenêtre de navigation privée ?', 'How do I open a private window?'), L('Avec <kbd>Ctrl</kbd> <kbd>Maj</kbd> <kbd>N</kbd>, ou menu ⋮ › Nouvelle fenêtre privée. La fenêtre est violette : historique, cookies et session sont effacés à sa fermeture. Tes favoris restent consultables, mais tu ne peux pas en ajouter depuis cette fenêtre.', 'With <kbd>Ctrl</kbd> <kbd>Shift</kbd> <kbd>N</kbd>, or menu ⋮ › New private window. The window is purple: history, cookies and session are erased when it closes. You can still open your bookmarks, but you can’t add any from that window.')),
        ('langue', L('Anomaly existe-t-il en anglais ?', 'Is Anomaly available in English?'), L('Oui : Paramètres › Général › Langue. Par défaut, Anomaly suit la langue de Windows, et le changement s’applique au redémarrage. Ce site existe aussi <a href="/en/faq/" lang="en" hreflang="en">en anglais</a>.', 'Yes: Settings › General › Language. By default, Anomaly follows the language of Windows, and the change applies after a restart.')),
        ('netflix', L('Netflix, Spotify ou Disney+ fonctionnent-ils ?', 'Do Netflix, Spotify or Disney+ work?'), L('Non. Ces sites exigent un module de lecture de contenu protégé (Widevine) que le moteur d’Anomaly n’inclut pas. Utilise un autre navigateur ou l’application officielle pour ces services.', 'No. These sites require a protected-content module (Widevine) that Anomaly’s engine doesn’t include. Use another browser or the official app for these services.')),
        ('theme', L('Comment changer le thème ou la couleur ?', 'How do I change the theme or color?'), L(f'Ouvre les Paramètres, section Apparence : thème sombre, clair ou système, et couleur d’accent. Tu peux aussi {a("nouveautes", "les essayer sur ce site")}.', f'Open Settings, Appearance section: dark, light or system theme, and accent color. You can also {a("nouveautes", "try them on this site")}.')))
    corps = f'''{tete_page('faq', L('Questions fréquentes', 'Frequently asked questions'), L('Les réponses aux questions les plus courantes sur Anomaly.', 'Answers to the most common questions about Anomaly.'), 'i-aide', True)}

    <section class="section">
      <div class="conteneur etroit">
{general}

{installation}

{utilisation}
      </div>
    </section>

{suite(L('Prêt à essayer ?', 'Ready to try it?'), L('Anomaly est gratuit, pour Windows 10 et 11. L’installation prend une minute.', 'Anomaly is free, for Windows 10 and 11. Installing takes a minute.'),
       bouton('telecharger', 'i-telechargement', L('Télécharger Anomaly', 'Download Anomaly'), True), bouton('feuille-de-route', 'i-route', L('Ce qui est prévu', 'What’s planned')))}'''
    return (L('Questions fréquentes — Anomaly', 'Frequently asked questions — Anomaly'),
            L('Anomaly est-il gratuit ? Fonctionne-t-il sur téléphone, Mac ou Linux ? Où sont mes données ? Extensions Chrome, bloqueur, navigation privée, Netflix, mises à jour : les réponses.', 'Is Anomaly free? Does it work on phones, Mac or Linux? Where is my data? Chrome extensions, blocker, private browsing, Netflix, updates: the answers.'), corps)


# ---------- Feuille de route ----------
def feuille_de_route():
    livre, prevu, pret = L('Livré', 'Shipped'), L('Prévu', 'Planned'), L('Prêt', 'Ready')

    def fiche(icone, bandeau, lignes, badge, cls='', attributs=''):
        items = '\n'.join(f'            <li><span class="numero">{n}</span><span class="intitule">{texte}</span><span class="badge{cls}">{badge}</span></li>' for n, texte in lignes)
        return f'''        <div class="carte fiche"{attributs}>
          <p class="bandeau">{ic(icone)}{bandeau}</p>
          <ul class="liste-fiche">
{items}
          </ul>
        </div>'''
    v13 = [('v1.3', titre) for _, titre, _ in cartes_13()]
    v12 = [('ANO-001', L('Bloqueur de publicités et de traqueurs', 'Ad and tracker blocker')), ('ANO-002', L('Actualités gaming et RP par flux RSS', 'Gaming and RP news through RSS feeds')), ('ANO-003', L('Mini-jeu SCP hors ligne (Brèche de confinement)', 'Offline SCP mini-game (Containment Breach)')),
           ('ANO-004', L('Navigation privée', 'Private browsing')), ('ANO-005', L('Interface en plusieurs langues (français et anglais)', 'Interface in several languages (French and English)')), ('v1.2', L('Extensions du Chrome Web Store', 'Chrome Web Store extensions'))]
    v11 = [('v1.1', t) for t in (L('Nouvelle interface, thèmes clair, sombre et système', 'New interface, with light, dark and system themes'), L('Couleur d’accent au choix', 'Accent color of your choice'), L('Autorisations des sites (caméra, micro, position, notifications)', 'Site permissions (camera, microphone, location, notifications)'),
                                 L('Raccourcis clavier des navigateurs', 'Browser keyboard shortcuts'), L('Alerte quand une nouvelle version est publiée', 'Alert when a new version is published'), L('Pages Favoris et Historique avec recherche', 'Bookmarks and History pages with search'))]
    archives = L('Archives · version', 'Archives · version')
    corps = f'''{tete_page('feuille-de-route', nom('feuille-de-route'), L('Ce qui est prévu pour les prochaines versions, et ce qui est déjà arrivé.', 'What is planned for the next versions, and what has already arrived.'), 'i-route', True)}

    <section class="section">
      <div class="conteneur etroit">
        {intertitre(prevu)}
{fiche('i-nouvelle', L('Prochaine version · 1.3', 'Next version · 1.3'), v13, pret, ' euclid', avant(V))}
{fiche('i-cadenas', L('Feuille de route · accès public', 'Roadmap · public access'), [('ANO-006', L('Installateurs pour macOS et Linux', 'Installers for macOS and Linux')), ('ANO-007', L('Version Microsoft Store, sans avertissement de Windows', 'Microsoft Store version, without any Windows warning'))], prevu)}
        <p class="aide note-route">{L('Aucune date n’est promise, et l’ordre peut changer.', 'No dates are promised, and the order may change.')} {lien_externe(g.CONTACT, L('Propose une idée sur GitHub', 'Suggest an idea on GitHub'))}</p>

        {intertitre(L('Déjà livré', 'Already shipped'))}
{fiche('i-fichier', archives + ' 1.3', v13, livre, ' safe', depuis(V))}
{fiche('i-fichier', archives + ' 1.2', v12, livre, ' safe')}
{fiche('i-fichier', archives + ' 1.1', v11, livre, ' safe')}
      </div>
    </section>

{suite(L('Ce qui est déjà disponible', 'What is already available'), L('Serveurs RP en page d’accueil, base SCP, annuaire Discord, extensions Chrome, bloqueur de publicités : tout fonctionne dès aujourd’hui.', 'RP servers on the home page, SCP database, Discord directory, Chrome extensions, ad blocker: it all works today.'),
       bouton('fonctionnalites', 'i-blocs', L('Voir les fonctionnalités', 'See the features'), True), bouton('telecharger', 'i-telechargement', nom('telecharger')))}'''
    return (f'{nom("feuille-de-route")} — Anomaly',
            L('Les fonctions prévues pour Anomaly (installateurs macOS et Linux) et celles déjà livrées, version par version.', 'The features planned for Anomaly (macOS and Linux installers) and those already shipped, version by version.'), corps)


# ---------- Confidentialité ----------
MAJ_CONFIDENTIALITE = '2026-12-23'  # à changer avec le texte


def confidentialite():
    def liste(*points):
        return '<ul>' + ''.join(f'\n          <li><strong>{t}</strong> {d}</li>' for t, d in points) + '\n        </ul>'
    parties = [
        (L('En bref', 'In short'), [
            '<p>' + L('Anomaly n’envoie rien à ses auteurs : pas de compte, pas de publicité, pas de mesure d’audience. Tes données restent sur ton ordinateur.', 'Anomaly sends nothing to its authors: no account, no advertising, no analytics. Your data stays on your computer.') + '</p>']),
        (L('Ce qui reste sur ton ordinateur', 'What stays on your computer'), [
            '<p>' + L('Favoris, historique, onglets ouverts, réglages, autorisations des sites, liste des téléchargements, extensions, serveurs RP et fiches SCP : Anomaly les enregistre dans ton dossier d’utilisateur Windows.', 'Bookmarks, history, open tabs, settings, site permissions, download list, extensions, RP servers and SCP entries: Anomaly saves them in your Windows user folder.') + '</p>',
            '<p>' + L('Les mots de passe et les cookies y sont chiffrés avec ta session Windows. Les mots de passe ne sont enregistrés que si tu acceptes, et ne sont jamais envoyés ailleurs que sur le site où tu les utilises.', 'Passwords and cookies are encrypted there with your Windows session. Passwords are only saved if you agree, and are never sent anywhere except to the site where you use them.') + '</p>']),
        (L('Ce qu’Anomaly demande à Internet', 'What Anomaly asks the Internet for'), [
            '<p>' + L('Comme pour toute connexion, chaque service contacté voit ton adresse IP. Voici lesquels, et pourquoi :', 'As with any connection, each service contacted sees your IP address. Here is which ones, and why:') + '</p>',
            liste(
                (L('Les sites que tu ouvres.', 'The sites you open.'), L('Ils reçoivent la même chose qu’avec un autre navigateur, et appliquent leurs propres règles.', 'They receive the same things as with any other browser, and apply their own policies.')),
                (L('Ton moteur de recherche.', 'Your search engine.'), L('Il reçoit ta recherche quand tu la valides. C’est Google au départ ; tu peux en choisir un autre dans les Paramètres. Les suggestions affichées pendant que tu écris viennent de ton historique et de tes favoris : rien n’est envoyé à ce moment-là.', 'It receives your search when you submit it. It is Google at first; you can choose another one in Settings. The suggestions shown while you type come from your history and bookmarks: nothing is sent at that point.')),
                (L('GitHub.', 'GitHub.'), L('Pour télécharger les listes du bloqueur de publicités et, avec la version de ce site, chercher les mises à jour. Tu peux désactiver cette recherche dans Paramètres › À propos.', 'To download the ad blocker’s lists and, with the version from this site, to look for updates. You can turn that check off in Settings › About.')),
                (L('Google.', 'Google.'), L('Si tu installes des extensions du Chrome Web Store : leur identifiant est envoyé pour les télécharger et les mettre à jour. Le dictionnaire du correcteur d’orthographe vient aussi d’un serveur de Google ; ce que tu écris n’est pas envoyé.', 'If you install extensions from the Chrome Web Store: their identifiers are sent to download and update them. The spell checker’s dictionary also comes from a Google server; what you type is not sent.')),
                (L('Les flux d’actualités.', 'News feeds.'), L('Quand tu ouvres la page Actualités, les sites de la liste sont interrogés. Tu peux changer cette liste.', 'When you open the News page, the sites in the list are contacted. You can change that list.')),
                (L('Les serveurs RP que tu ajoutes.', 'The RP servers you add.'), L('Pour afficher leur état et, si tu actives l’alerte, t’avertir quand ils ouvrent.', 'To show their status and, if you turn the alert on, to tell you when they open.')))]),
        (L('Caméra, micro et position', 'Camera, microphone and location'), [
            '<p>' + L('Un site ne peut les utiliser que si tu acceptes. Ta réponse est retenue pour ce site, et tu peux la changer dans Paramètres › Confidentialité.', 'A site can only use them if you agree. Your answer is remembered for that site, and you can change it in Settings › Privacy.') + '</p>']),
        (L('Extensions', 'Extensions'), [
            '<p>' + L('Une extension peut lire les pages que tu visites, selon les permissions affichées à l’installation. Elle est faite par quelqu’un d’autre et suit ses propres règles : n’installe que celles en qui tu as confiance.', 'An extension can read the pages you visit, depending on the permissions shown at installation. It is made by someone else and follows its own policy: only install the ones you trust.') + '</p>']),
        (L('Effacer tes données', 'Erase your data'), [
            '<p>' + L('Paramètres › Confidentialité permet d’effacer l’historique, les cookies, le cache, les mots de passe et les autorisations. En navigation privée, rien n’est gardé à la fermeture de la fenêtre.', 'Settings › Privacy lets you erase the history, cookies, cache, passwords and permissions. In private browsing, nothing is kept once the window is closed.') + '</p>',
            '<p>' + L('Avec la version de ce site, tes données restent après la désinstallation, pour les retrouver si tu réinstalles Anomaly. Pour tout supprimer, efface aussi le dossier <code>%APPDATA%\\mon-navigateur</code>.', 'With the version from this site, your data remains after uninstalling, so that you find it again if you reinstall Anomaly. To delete everything, also erase the <code>%APPDATA%\\mon-navigateur</code> folder.') + '</p>']),
        (L('Microsoft Store', 'Microsoft Store'), [
            '<p>' + L('La version Microsoft Store, en préparation, est installée et mise à jour par Microsoft, selon ses propres règles. Microsoft donne aux auteurs des chiffres globaux (nombre d’installations, pannes), qui ne permettent pas de savoir qui tu es. Windows supprime les données de cette version quand tu la désinstalles.', 'The Microsoft Store version, in preparation, is installed and updated by Microsoft, under its own policy. Microsoft gives the authors overall figures (number of installations, crashes) that don’t reveal who you are. Windows deletes this version’s data when you uninstall it.') + '</p>']),
        (L('Ce site', 'This site'), [
            '<p>' + L(f'Il ne dépose aucun cookie et ne mesure pas l’audience : voir les <a href="{url("mentions")}">mentions légales</a>.', f'It sets no cookies and has no analytics: see the <a href="{url("mentions")}">legal notice</a>.') + '</p>']),
        (L('Une question ?', 'Any questions?'), [
            '<p>' + L(f'Écris sur {lien_externe(g.CONTACT, "la page GitHub d’Anomaly")} : ton message y sera public, donc n’y mets pas d’information personnelle. Si cette page change, la date ci-dessous change aussi.', f'Write on {lien_externe(g.CONTACT, "Anomaly’s GitHub page")}: your message will be public, so don’t include personal information. If this page changes, so does the date below.') + '</p>',
            '<p>' + L('Dernière mise à jour :', 'Last updated:') + f' {date(MAJ_CONFIDENTIALITE)}.</p>']),
    ]
    blocs = '\n\n'.join(f'        <h2>{titre}</h2>\n' + '\n'.join(f'        {p}' for p in ps) for titre, ps in parties)
    corps = f'''{tete_page('confidentialite', L('Confidentialité', 'Privacy'), L('Ce qu’Anomaly garde sur ton ordinateur, et ce qui passe par Internet.', 'What Anomaly keeps on your computer, and what goes through the Internet.'), 'i-bouclier', True)}

    <section class="section">
      <div class="conteneur etroit">
        <div class="carte contenu-texte">
{blocs}
        </div>
      </div>
    </section>'''
    return (L('Confidentialité — Anomaly', 'Privacy — Anomaly'), L('Politique de confidentialité du navigateur Anomaly : aucune donnée envoyée à ses auteurs, ce qui reste sur ton ordinateur et les services contactés.', 'Privacy policy of the Anomaly browser: no data sent to its authors, what stays on your computer and the services it contacts.'), corps)


# ---------- Mentions légales ----------
def mentions():
    paragraphes = [
        (L('Éditeur du site', 'Publisher'), [L(f'Lure et un autre auteur<br>\n        Directeur de la publication : Lure<br>\n        Contact : {lien_externe(g.CONTACT, "page GitHub d’Anomaly")}', f'Lure and one other author<br>\n        Publication director: Lure<br>\n        Contact: {lien_externe(g.CONTACT, "Anomaly’s GitHub page")}')]),
        (L('Hébergement', 'Hosting'), [L('Ce site est hébergé par Netlify, Inc. (netlify.com). L’installateur du navigateur est hébergé par GitHub, Inc. (github.com).', 'This site is hosted by Netlify, Inc. (netlify.com). The browser’s installer is hosted by GitHub, Inc. (github.com).')]),
        (L('Données personnelles', 'Personal data'), [
            L('Ce site ne dépose aucun cookie et n’utilise aucun outil de mesure d’audience. Comme tout hébergeur, le service d’hébergement peut conserver des journaux techniques (adresse IP, date de requête) pour assurer la sécurité et le bon fonctionnement du service.', 'This site sets no cookies and uses no audience measurement. Like any host, the hosting service may keep technical logs (IP address, request date) to keep the service secure and running.'),
            L('Si tu changes le thème ou la couleur d’accent du site, ce choix est enregistré dans ton navigateur (stockage local) pour les visites suivantes. Il n’est jamais envoyé à un serveur, et tu peux l’effacer avec les données de navigation.', 'If you change the site’s theme or accent color, that choice is saved in your browser (local storage) for your next visits. It is never sent to a server, and you can erase it with your browsing data.'),
            L(f'Le navigateur Anomaly n’a ni compte utilisateur ni synchronisation en ligne, et n’envoie rien à ses auteurs. La page <a href="{url("confidentialite")}">Confidentialité</a> détaille ce qu’il garde sur l’ordinateur et les services auxquels il se connecte.', f'The Anomaly browser has no user account and no online sync, and sends nothing to its authors. The <a href="{url("confidentialite")}">Privacy</a> page details what it keeps on the computer and the services it connects to.')]),
        (L('Non-affiliation', 'No affiliation'), [L('Anomaly est un projet indépendant. Il n’est ni approuvé, ni sponsorisé, ni affilié à la SCP Foundation, à ses auteurs, ni à aucun éditeur de navigateur (Google, Opera, Microsoft…). Les marques citées appartiennent à leurs propriétaires respectifs.', 'Anomaly is an independent project. It is not endorsed by, sponsored by or affiliated with the SCP Foundation, its authors, or any browser publisher (Google, Opera, Microsoft…). The trademarks mentioned belong to their respective owners.')]),
        (L('Contenus SCP', 'SCP content'), [L(f'Les fiches SCP d’exemple fournies avec le navigateur, visibles sur certaines captures de ce site, sont des résumés adaptés d’articles du {lien_externe("https://scp-wiki.wikidot.com/", "SCP Wiki")}, publiés sous licence {lien_externe("https://creativecommons.org/licenses/by-sa/3.0/deed.fr", "Creative Commons Attribution-ShareAlike 3.0")}. Ces résumés sont diffusés sous la même licence, et chaque fiche renvoie vers l’article d’origine. La fiche SCP-682 des captures est adaptée de l’article de Dr Gears et Epic Phail Spy. Elles ne constituent pas des textes officiels de la SCP Foundation.', f'The sample SCP entries that come with the browser, visible in some screenshots on this site, are summaries adapted from articles of the {lien_externe("https://scp-wiki.wikidot.com/", "SCP Wiki")}, published under the {lien_externe("https://creativecommons.org/licenses/by-sa/3.0/", "Creative Commons Attribution-ShareAlike 3.0")} license. These summaries are released under the same license, and each entry links to the original article. The SCP-682 entry in the screenshots is adapted from the article by Dr Gears and Epic Phail Spy. They are not official SCP Foundation texts.')]),
        (L('Logiciels libres utilisés', 'Free software used'), [
            L('Anomaly repose sur Electron et Chromium, des logiciels libres soumis à leurs propres licences (notamment MIT et BSD), ainsi que sur les bibliothèques adm-zip, electron-chrome-extensions et electron-chrome-web-store (licence MIT) et @ghostery/adblocker-electron (licence MPL 2.0). Le bloqueur de publicités utilise les listes de filtres EasyList et EasyPrivacy, téléchargées depuis Internet et soumises à leurs propres licences.', 'Anomaly is built on Electron and Chromium, free software under their own licenses (including MIT and BSD), and on the adm-zip, electron-chrome-extensions and electron-chrome-web-store libraries (MIT license) and @ghostery/adblocker-electron (MPL 2.0 license). The ad blocker uses the EasyList and EasyPrivacy filter lists, downloaded from the Internet and subject to their own licenses.'),
            L('Le site et le navigateur utilisent les polices Inter et JetBrains Mono, distribuées sous licence SIL Open Font License 1.1 (textes des licences dans le dossier <code>polices</code> du site).', 'The site and the browser use the Inter and JetBrains Mono fonts, distributed under the SIL Open Font License 1.1 (license texts in the site’s <code>polices</code> folder).')]),
        (L('Absence de garantie', 'No warranty'), [L('Le navigateur est fourni « en l’état », sans garantie d’aucune sorte. Les extensions tierces chargées par l’utilisateur relèvent de la responsabilité de leurs auteurs.', 'The browser is provided “as is”, without warranty of any kind. Third-party extensions loaded by the user are the responsibility of their authors.')]),
    ]
    blocs = '\n\n'.join(f'        <h2>{titre}</h2>\n' + '\n'.join(f'        <p>{p}</p>' for p in ps) for titre, ps in paragraphes)
    corps = f'''{tete_page('mentions', L('Mentions légales et licences', 'Legal notice and licenses'), L('Éditeur, hébergement, données personnelles et licences.', 'Publisher, hosting, personal data and licenses.'), 'i-info', True)}

    <section class="section">
      <div class="conteneur etroit">
        <div class="carte contenu-texte">
{blocs}
        </div>
      </div>
    </section>'''
    return (L('Mentions légales et licences — Anomaly', 'Legal notice and licenses — Anomaly'), L('Mentions légales, données personnelles et licences du site Anomaly.', 'Legal notice, personal data and licenses for the Anomaly site.'), corps)


# ---------- Page introuvable ----------
def introuvable():
    utiles = ''.join(f'\n        <li><a class="puce" href="{url(c)}">{ic(g.ICONES[c])}{nom(c)}</a></li>' for c in ('fonctionnalites', 'telecharger', 'faq'))
    return g.document(L('Page introuvable — Anomaly', 'Page not found — Anomaly'), '', None, f'''  <main class="page-erreur">
    <div class="fond-decor" aria-hidden="true"></div>
    <div class="erreur">
      <div class="illustration">{g.LOGO}</div>
      <h1>{L('Anomalie détectée : cette page n’existe pas', 'Anomaly detected: this page doesn’t exist')}</h1>
      <p>{L('L’adresse demandée est introuvable sur ce site. Elle a peut-être été déplacée ou mal saisie.', 'The address you asked for can’t be found on this site. It may have moved or been mistyped.')}</p>
      <div class="boutons">
        <a class="bouton principal" href="{url('accueil')}">{ic('i-accueil')}{L('Retour à l’accueil', 'Back to home')}</a>
      </div>
      <ul class="liens-utiles" aria-label="{L('Pages utiles', 'Useful pages')}">{utiles}
      </ul>
      <p class="code-erreur mono">{L('ERREUR 404 · PAGE INTROUVABLE', 'ERROR 404 · PAGE NOT FOUND')}</p>
    </div>
  </main>''', robots='noindex', nu=True)


PAGES = {'accueil': accueil, 'fonctionnalites': fonctionnalites, 'nouveautes': nouveautes, 'telecharger': telecharger, 'faq': faq, 'feuille-de-route': feuille_de_route, 'confidentialite': confidentialite, 'mentions': mentions}


def plan_du_site():
    lignes = []
    for cle in PAGES:
        if cle == 'mentions':
            continue
        alternatives = ''.join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{g.SITE}{url(cle, code)}"/>' for code in g.LANGUES)
        lignes += [f'  <url><loc>{g.SITE}{url(cle, code)}</loc>{alternatives}</url>' for code in g.LANGUES]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(lignes) + '\n</urlset>\n'


def tout():
    fichiers = {}
    for code in g.LANGUES:
        g.choisir_langue(code)
        for cle, page in PAGES.items():
            titre, description, corps = page()
            fichiers[g.fichier(cle)] = g.document(titre, description, cle, corps)
        fichiers['404.html' if code == 'fr' else 'en/404.html'] = introuvable()
    fichiers['sitemap.xml'] = plan_du_site()
    return fichiers


if __name__ == '__main__':
    verifier = '--verifier' in sys.argv
    perimes = []
    for chemin, contenu in tout().items():
        cible = os.path.join(g.RACINE, chemin)
        ancien = open(cible, encoding='utf-8').read() if os.path.exists(cible) else None
        if ancien == contenu:
            continue
        perimes.append(chemin)
        if not verifier:
            os.makedirs(os.path.dirname(cible), exist_ok=True)
            with open(cible, 'w', encoding='utf-8') as f:
                f.write(contenu)
    if verifier and perimes:
        sys.exit('Pages à régénérer (python3 outils/generer.py) : ' + ', '.join(perimes))
    print('Toutes les pages sont à jour.' if not perimes else f'{len(perimes)} fichiers écrits : ' + ', '.join(perimes))
