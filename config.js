// ============================================================
//  CONFIGURATION DU SITE — le seul fichier à modifier à chaque version
// ============================================================
window.ANOMALY_CONFIG = {
  // Numéro de version affiché sur le site
  version: "1.2.0",

  // Lien DIRECT vers l'installateur Windows (.exe).
  // Exemple GitHub Releases :
  //   https://github.com/TON-PSEUDO/anomaly-releases/releases/download/v1.0.0/Anomaly-Setup-1.0.0.exe
  // Tant que ce champ est vide, le bouton affiche « Bientôt disponible ».
  downloadUrl: "https://github.com/Lucas66555/anomaly-releases/releases/download/v1.2.0/Anomaly-Setup-1.2.0.exe",

  // Empreinte SHA-256 du fichier (facultatif mais recommandé : elle permet aux
  // visiteurs de vérifier que le fichier n'a pas été modifié).
  // Calcul sous Windows :  certutil -hashfile "Anomaly-Setup-1.0.0.exe" SHA256
  sha256: "b14db13b7fcd863be48c1f9de9c0afe1db42a1f0407561c5671b949b3214b911",

  // Informations facultatives affichées sous le bouton
  // Les pages en anglais les traduisent toutes seules.
  taille: "115 Mo",             // ex. "115 Mo"
  dateSortie: "2026-12-18"      // année-mois-jour
};
