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
  var ACCENTS = ['#e0263f', '#f26b1d', '#e5a50a', '#2fbf71', '#14b8c4', '#3b82f6', '#8b5cf6', '#ec4899'];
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
    if (accent === ACCENTS[0]) racine.style.removeProperty('--accent');
    else racine.style.setProperty('--accent', accent);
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
