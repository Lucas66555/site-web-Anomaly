// Thème (sombre, clair ou système) et couleur d'accent, comme dans Anomaly.
// Chargé dans <head> pour appliquer le bon thème avant l'affichage de la page,
// et pour rediriger les anciens liens de la page unique vers les nouvelles pages.
// Le choix du visiteur reste dans son navigateur (stockage local), rien n'est envoyé.
(function () {
  'use strict';

  // Anciens liens de la page unique (…/#faq) : direction la nouvelle page, avant tout affichage.
  var anciensLiens = {
    '#fonctionnalites': '/fonctionnalites/',
    '#nouveautes': '/nouveautes/',
    '#installation': '/telecharger/',
    '#verification': '/telecharger/#verification',
    '#faq': '/faq/',
    '#feuille-de-route': '/feuille-de-route/'
  };
  var chemin = window.location.pathname;
  if ((chemin === '/' || chemin === '/index.html') && anciensLiens[window.location.hash]) {
    window.location.replace(anciensLiens[window.location.hash]);
    return;
  }

  var racine = document.documentElement;
  racine.classList.add('js');
  // Pour chaque couleur, les variantes lisibles calculées par le navigateur (principal/couleurs.js) :
  // texte en thème sombre, texte en thème clair, bouton plein, texte du bouton, bouton survolé.
  var VARIANTES = {
    '#e0263f': ['#e96375', '#b31e32', '#e0263f', '#ffffff', '#c12136'],
    '#f26b1d': ['#f26b1d', '#a04713', '#c25617', '#ffffff', '#a74a14'],
    '#e5a50a': ['#e5a50a', '#805c06', '#e5a50a', '#15161b', '#e9b22c'],
    '#2fbf71': ['#2fbf71', '#1b6f42', '#2fbf71', '#15161b', '#4cc885'],
    '#14b8c4': ['#14b8c4', '#0c6e76', '#14b8c4', '#15161b', '#35c2cc'],
    '#3b82f6': ['#4f8ff7', '#2a5eb1', '#3472d8', '#ffffff', '#2d62ba'],
    '#8b5cf6': ['#a079f8', '#6c48c0', '#8558ec', '#ffffff', '#724ccb'],
    '#ec4899': ['#ee57a1', '#a5326b', '#cb3e84', '#ffffff', '#af3572']
  };
  var ACCENTS = Object.keys(VARIANTES);
  var media = window.matchMedia ? window.matchMedia('(prefers-color-scheme: light)') : null;

  function lire(cle) {
    try { return window.localStorage.getItem(cle); } catch (e) { return null; }
  }
  function ecrire(cle, valeur) {
    try {
      if (valeur === null) window.localStorage.removeItem(cle);
      else window.localStorage.setItem(cle, valeur);
    } catch (e) { /* stockage indisponible : le choix vaut pour cette page seulement */ }
  }

  var choixTheme = lire('anomaly-theme');
  if (choixTheme !== 'sombre' && choixTheme !== 'clair') choixTheme = 'systeme';
  var accent = lire('anomaly-accent');
  if (ACCENTS.indexOf(accent) === -1) accent = ACCENTS[0];

  function appliquer() {
    var theme = choixTheme === 'systeme' ? (media && media.matches ? 'clair' : 'sombre') : choixTheme;
    racine.setAttribute('data-theme', theme);
    racine.setAttribute('data-choix-theme', choixTheme);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'clair' ? '#e9ebf0' : '#0e0f13');
    var v = VARIANTES[accent];
    var couleurs = { '--accent': accent, '--accent-texte': theme === 'clair' ? v[1] : v[0], '--accent-fond': v[2], '--sur-accent': v[3], '--accent-survol': v[4] };
    Object.keys(couleurs).forEach(function (nom) { racine.style.setProperty(nom, couleurs[nom]); });
    var evenement;
    try {
      evenement = new CustomEvent('anomaly:apparence', { detail: { theme: theme, choix: choixTheme, accent: accent } });
    } catch (e) { return; }
    document.dispatchEvent(evenement);
  }

  if (media) {
    var suivre = function () { if (choixTheme === 'systeme') appliquer(); };
    if (media.addEventListener) media.addEventListener('change', suivre);
    else if (media.addListener) media.addListener(suivre);
  }

  window.AnomalyApparence = {
    ACCENTS: ACCENTS,
    etat: function () {
      return { theme: racine.getAttribute('data-theme'), choix: choixTheme, accent: accent };
    },
    definirTheme: function (choix) {
      if (choix !== 'sombre' && choix !== 'clair') choix = 'systeme';
      choixTheme = choix;
      ecrire('anomaly-theme', choix === 'systeme' ? null : choix);
      appliquer();
    },
    definirAccent: function (couleur) {
      if (ACCENTS.indexOf(couleur) === -1) return;
      accent = couleur;
      ecrire('anomaly-accent', couleur === ACCENTS[0] ? null : couleur);
      appliquer();
    }
  };

  appliquer();
})();
