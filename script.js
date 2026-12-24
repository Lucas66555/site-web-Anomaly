(function () {
  'use strict';

  var cfg = window.ANOMALY_CONFIG || {};
  var url = (cfg.downloadUrl || '').trim();
  var disponible = url.length > 0;
  var apparence = window.AnomalyApparence;

  var anglais = document.documentElement.lang === 'en';
  function T(fr, en) { return anglais ? en : fr; }

  document.documentElement.classList.add('js');

  // --- Boutons de téléchargement ---
  document.querySelectorAll('[data-download]').forEach(function (bouton) {
    var label = bouton.querySelector('.label');
    if (disponible) {
      bouton.setAttribute('href', url);
      bouton.setAttribute('rel', 'noopener');
    } else {
      bouton.classList.add('indisponible');
      bouton.setAttribute('aria-disabled', 'true');
      if (label) label.textContent = T('Bientôt disponible', 'Coming soon');
    }
  });

  // --- Informations de version ---
  document.querySelectorAll('[data-version]').forEach(function (el) {
    el.textContent = cfg.version || '—';
  });
  function afficherInfo(cle, valeur) {
    if (!valeur) return;
    document.querySelectorAll('[data-' + cle + ']').forEach(function (el) { el.textContent = valeur; });
    document.querySelectorAll('[data-' + cle + '-wrap]').forEach(function (el) { el.hidden = false; });
  }
  function dateLisible(texte) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(texte || '')) return texte;
    return new Date(texte + 'T12:00:00').toLocaleDateString(T('fr-FR', 'en-US'), { day: 'numeric', month: 'long', year: 'numeric' });
  }
  afficherInfo('size', anglais ? (cfg.taille || '').replace(/Mo$/, 'MB') : cfg.taille);
  afficherInfo('date', dateLisible(cfg.dateSortie));

  // --- Textes liés à une version : data-depuis="1.3.1" s'affiche dès que config.js annonce la 1.3.1
  //     ou plus, data-avant="1.3.1" jusque-là. ---
  function versionAuMoins(version, reference) {
    var a = String(version || '0').split('.').map(Number);
    var b = reference.split('.').map(Number);
    for (var i = 0; i < 3; i++) {
      var x = a[i] || 0, y = b[i] || 0;
      if (x !== y) return x > y;
    }
    return true;
  }
  document.querySelectorAll('[data-depuis]').forEach(function (el) { el.hidden = !versionAuMoins(cfg.version, el.getAttribute('data-depuis')); });
  document.querySelectorAll('[data-avant]').forEach(function (el) { el.hidden = versionAuMoins(cfg.version, el.getAttribute('data-avant')); });

  // --- Notification, comme dans le navigateur ---
  var notification = document.getElementById('notification');
  var minuterie;
  function notifier(texte) {
    if (!notification) return;
    notification.querySelector('span').textContent = texte;
    notification.classList.add('visible');
    clearTimeout(minuterie);
    minuterie = setTimeout(function () { notification.classList.remove('visible'); }, 2200);
  }

  // --- Empreinte SHA-256 ---
  var sha = (cfg.sha256 || '').trim();
  if (sha) {
    var bloc = document.getElementById('verification');
    var valeur = document.getElementById('sha-valeur');
    var copier = document.getElementById('sha-copier');
    if (bloc && valeur) {
      valeur.textContent = sha;
      bloc.hidden = false;
    }
    if (copier && navigator.clipboard) {
      copier.addEventListener('click', function () {
        navigator.clipboard.writeText(sha).then(function () {
          notifier(T('Empreinte copiée', 'Fingerprint copied'));
        }).catch(function () {
          notifier(T('Copie impossible : sélectionne l’empreinte à la main', 'Couldn’t copy: select the fingerprint by hand'));
        });
      });
    } else if (copier) {
      copier.hidden = true;
    }
  }

  // --- Captures : version sombre ou claire selon le thème du site ---
  function themeActuel() {
    return document.documentElement.getAttribute('data-theme') === 'clair' ? 'clair' : 'sombre';
  }
  function majCaptures() {
    var theme = themeActuel();
    document.querySelectorAll('img.capture-theme').forEach(function (img) {
      var src = img.getAttribute('data-' + theme);
      if (src && img.getAttribute('src') !== src) img.setAttribute('src', src);
    });
  }

  // --- Galerie de captures ---
  var grande = document.getElementById('galerie-image');
  var choixGalerie = document.querySelectorAll('.galerie .segment');
  choixGalerie.forEach(function (lien) {
    lien.addEventListener('click', function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0 || !grande) return;
      e.preventDefault();
      grande.setAttribute('data-sombre', lien.getAttribute('data-sombre'));
      grande.setAttribute('data-clair', lien.getAttribute('data-clair'));
      grande.alt = lien.getAttribute('data-alt') || '';
      choixGalerie.forEach(function (autre) {
        var actif = autre === lien;
        autre.classList.toggle('actif', actif);
        if (actif) autre.setAttribute('aria-current', 'true');
        else autre.removeAttribute('aria-current');
      });
      majCaptures();
    });
  });

  // --- Thème et couleur d'accent ---
  function majReglages() {
    if (!apparence) return;
    var etat = apparence.etat();
    document.querySelectorAll('[data-theme-choix]').forEach(function (b) {
      var actif = b.getAttribute('data-theme-choix') === etat.choix;
      b.classList.toggle('actif', actif);
      b.setAttribute('aria-pressed', actif ? 'true' : 'false');
    });
    document.querySelectorAll('[data-accent]').forEach(function (b) {
      var actif = b.getAttribute('data-accent') === etat.accent;
      b.classList.toggle('actif', actif);
      b.setAttribute('aria-pressed', actif ? 'true' : 'false');
    });
    var bouton = document.getElementById('bouton-theme');
    if (bouton) {
      var texte = etat.theme === 'clair' ? T('Passer au thème sombre', 'Switch to dark theme') : T('Passer au thème clair', 'Switch to light theme');
      bouton.setAttribute('aria-label', texte);
      bouton.setAttribute('title', texte);
    }
  }
  if (apparence) {
    var boutonTheme = document.getElementById('bouton-theme');
    if (boutonTheme) {
      boutonTheme.addEventListener('click', function () {
        apparence.definirTheme(themeActuel() === 'clair' ? 'sombre' : 'clair');
      });
    }
    document.querySelectorAll('[data-theme-choix]').forEach(function (b) {
      b.addEventListener('click', function () { apparence.definirTheme(b.getAttribute('data-theme-choix')); });
    });
    document.querySelectorAll('[data-accent]').forEach(function (b) {
      b.addEventListener('click', function () { apparence.definirAccent(b.getAttribute('data-accent')); });
    });
  }
  document.addEventListener('anomaly:apparence', function () { majCaptures(); majReglages(); });
  majCaptures();
  majReglages();

  // --- Menu des petits écrans (bouton ☰) ---
  var boutonMenu = document.getElementById('bouton-menu');
  var menu = document.getElementById('menu-mobile');
  if (boutonMenu && menu) {
    var menuOuvert = false;
    var derriere = document.querySelectorAll('main, footer');
    var basculerMenu = function (ouvrir, rendreFocus) {
      menuOuvert = ouvrir;
      menu.hidden = !ouvrir;
      boutonMenu.setAttribute('aria-expanded', ouvrir ? 'true' : 'false');
      boutonMenu.setAttribute('aria-label', ouvrir ? T('Fermer le menu', 'Close the menu') : T('Ouvrir le menu', 'Open the menu'));
      document.documentElement.classList.toggle('menu-ouvert', ouvrir);
      // Le contenu caché derrière le menu ne doit pas recevoir le focus clavier.
      derriere.forEach(function (el) { el.inert = ouvrir; });
      if (!ouvrir && rendreFocus) boutonMenu.focus();
    };
    boutonMenu.addEventListener('click', function () { basculerMenu(!menuOuvert, false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menuOuvert) basculerMenu(false, true);
    });
    menu.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('a')) basculerMenu(false, false);
    });
    var ecranLarge = window.matchMedia('(min-width: 960px)');
    var suivreLargeur = function () { if (ecranLarge.matches && menuOuvert) basculerMenu(false, false); };
    if (ecranLarge.addEventListener) ecranLarge.addEventListener('change', suivreLargeur);
    else if (ecranLarge.addListener) ecranLarge.addListener(suivreLargeur);
    // Retour arrière : la page revient du cache avec le menu fermé.
    window.addEventListener('pageshow', function () { if (menuOuvert) basculerMenu(false, false); });
  }

  // --- FAQ : un lien vers …/faq/#telephone ouvre directement la réponse ---
  function ouvrirDepuisAncre() {
    var id = window.location.hash.slice(1);
    if (!id) return;
    var cible = document.getElementById(decodeURIComponent(id));
    if (cible && cible.tagName === 'DETAILS') cible.open = true;
  }
  ouvrirDepuisAncre();
  window.addEventListener('hashchange', ouvrirDepuisAncre);

  // --- Avertissement si le visiteur n'est pas sous Windows ---
  var note = document.getElementById('note-os');
  if (note && !/Windows/i.test(navigator.userAgent)) note.hidden = false;

  // --- Année du pied de page ---
  var annee = document.getElementById('annee');
  if (annee) annee.textContent = String(new Date().getFullYear());

  // --- Apparition douce des cartes au défilement ---
  var cartes = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var observateur = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('visible'); observateur.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    cartes.forEach(function (c) { observateur.observe(c); });
  } else {
    cartes.forEach(function (c) { c.classList.add('visible'); });
  }
})();
