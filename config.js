// ============================================================
//  CONFIGURATION DU SITE — le seul fichier à modifier à chaque version
// ============================================================
window.ANOMALY_CONFIG = {
  // Numéro de version affiché sur le site
  version: "1.3.2",

  // Lien DIRECT vers l'installateur Windows (.exe).
  // Exemple GitHub Releases :
  //   https://github.com/TON-PSEUDO/anomaly-releases/releases/download/v1.0.0/Anomaly-Setup-1.0.0.exe
  // Tant que ce champ est vide, le bouton affiche « Bientôt disponible ».
  downloadUrl: "https://github.com/Lucas66555/anomaly-releases/releases/download/v1.3.2/Anomaly-Setup-1.3.2.exe",

  // Empreinte SHA-256 du fichier (facultatif mais recommandé : elle permet aux
  // visiteurs de vérifier que le fichier n'a pas été modifié).
  // Calcul sous Windows :  certutil -hashfile "Anomaly-Setup-1.0.0.exe" SHA256
  sha256: "1c71d8e3394aac761b15cdd6707e47944088c3e92bd3728e0fe8fd2ac7ceed9b",

  // Informations facultatives affichées sous le bouton
  // Les pages en anglais les traduisent toutes seules.
  taille: "117 Mo",             // ex. "115 Mo"
  dateSortie: "2026-12-24"      // année-mois-jour
};
