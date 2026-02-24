# 🛡️ Vaccinateur Pro v1.0
**Station de Décontamination USB Automatique & Intelligente**

![Python](https://img.shields.io)
![Security](https://img.shields.io)
![License](https://img.shields.io)

## 🚀 Présentation
Le **Vaccinateur Pro** est une solution de cybersécurité conçue pour intercepter et neutraliser les menaces provenant de supports amovibles (clés USB, disques durs externes) avant qu'elles ne puissent infecter le système hôte.

## 🛡️ Fonctionnalités Clés
- **Interception Chirurgicale** : Détection via WMI avant le montage complet par l'Explorateur Windows.
- **Cordon Sanitaire** : Verrouillage matériel immédiat en mode *Lecture Seule* via Diskpart.
- **Analyse Triple-Couche** : 
  - *Signature* : Suppression des extensions .vbs, .lnk, .inf.
  - *Heuristique* : Scan interne des fichiers pour détecter du code malveillant.
  - *Structurelle* : Quarantaine des exécutables suspects à la racine.
- **Vaccination Active** : Injection d'un répertoire `autorun.inf` immuable.

## 🛠️ Installation & Compilation
1. Installer les dépendances :
   ```bash
   pip install wmi pywin32 customtkinter oletools pyinstaller