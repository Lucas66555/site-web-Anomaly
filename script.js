(function () {
  'use strict';

  var cfg = window.ANOMALY_CONFIG || {};
  var url = (cfg.downloadUrl || '').trim();
  var disponible = url.length > 0;
  var apparence = window.AnomalyApparence;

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
      bouton.setAttribute('href', '#installation');
      if (label) label.textContent = 'Bientôt disponible';
    }
  });

  // --- Informations de version ---
  document.querySelectorAll('[data-version]').forEach(function (el) {
    el.textContent = cfg.version || '—';
  });
  function afficherInfo(cle, valeur) {
    if (!valeur) return;
    var wrap = document.querySelector('[data-' + cle + '-wrap]');
    var cible = document.querySelector('[data-' + cle + ']');
    if (wrap && cible) { cible.textContent = valeur; wrap.hidden = false; }
  }
  afficherInfo('size', cfg.taille);
  afficherInfo('date', cfg.dateSortie);

  // --- Version 1.1 : « en préparation » tant que config.js annonce une version plus ancienne ---
  function versionAuMoins(version, reference) {
    var a = String(version || '0').split('.').map(Number);
    var b = reference.split('.').map(Number);
    for (var i = 0; i < 3; i++) {
      var x = a[i] || 0, y = b[i] || 0;
      if (x !== y) return x > y;
    }
    return true;
  }
  var sortie11 = versionAuMoins(cfg.version, '1.1.0');
  document.querySelectorAll('[data-avant-1-1]').forEach(function (el) { el.hidden = sortie11; });
  document.querySelectorAll('[data-apres-1-1]').forEach(function (el) { el.hidden = !sortie11; });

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
          notifier('Empreinte copiée');
        }).catch(function () {
          notifier('Copie impossible : sélectionne l’empreinte à la main');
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

  // --- Galerie de la version 1.1 ---
  var grande = document.getElementById('galerie-image');
  var choixGalerie = document.querySelectorAll('.galerie .segment');
  choixGalerie.forEach(function (lien) {
    lien.addEventListener('click', function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0 || !grande) return;
      e.preventDefault();
      var nom = lien.getAttribute('data-capture');
      grande.setAttribute('data-sombre', 'captures/' + nom + '.webp');
      grande.setAttribute('data-clair', 'captures/' + nom + '-clair.webp');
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
      var texte = etat.theme === 'clair' ? 'Passer au thème sombre' : 'Passer au thème clair';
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

  // --- Lien actif de l'en-tête selon la section visible ---
  var liensNav = document.querySelectorAll('.lien-nav');
  if (liensNav.length && 'IntersectionObserver' in window) {
    var parId = {};
    liensNav.forEach(function (l) { parId[l.getAttribute('href').slice(1)] = l; });
    var suivi = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (e) {
        if (!e.isIntersecting) return;
        liensNav.forEach(function (l) { l.classList.remove('actif'); });
        var lien = parId[e.target.id];
        if (lien) lien.classList.add('actif');
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    document.querySelectorAll('main > section[id]').forEach(function (s) { suivi.observe(s); });
  }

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
