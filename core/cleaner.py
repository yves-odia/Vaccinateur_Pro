import os
import subprocess
import time
import stat
import re


def inspecter_contenu_suspect(file_path):
    """Analyse heuristique du code interne (Patterns de hacking)."""
    signatures = [
        r"WScript\.Shell", r"powershell", r"CreateObject",
        r"eval\(", r"base64", r"cmd\.exe /c"
    ]
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            contenu = f.read(8000)  # Scan des 8 premiers Ko
            for pattern in signatures:
                if re.search(pattern, contenu, re.IGNORECASE):
                    return True
    except:
        pass
    return False


def deep_clean(drive_letter):
    """Moteur de désinfection de niveau Entreprise."""
    print(f"[CLEANER] Analyse multidimensionnelle : {drive_letter}")
    fichiers_nettoyes = 0

    # ÉTAPE 1 : Restauration de l'Intégrité (Commande Attrib Expert)
    # On force la visibilité de TOUT ce que le virus a tenté de masquer
    subprocess.run(['attrib', '-s', '-h', '-r', f'{drive_letter}\\*.*', '/s', '/d'], capture_output=True)

    # ÉTAPE 2 : Parcours Récursif du Support
    for root, dirs, files in os.walk(drive_letter):
        if "System Volume Information" in root:
            continue

        for file in files:
            file_path = os.path.join(root, file)
            name, ext = os.path.splitext(file)
            ext = ext.lower()

            # --- STRATÉGIE A : Suppression Radicale (Scripts) ---
            if ext in ['.lnk', '.vbs', '.vbe', '.inf', '.bat', '.cmd', '.scr']:
                try:
                    os.chmod(file_path, stat.S_IWRITE)
                    os.remove(file_path)
                    fichiers_nettoyes += 1
                    print(f"[!] SCRIPT NEUTRALISÉ : {file}")
                except:
                    pass

            # --- STRATÉGIE B : Heuristique (Fichiers textes/webs) ---
            elif ext in ['.txt', '.js', '.html', '.ps1']:
                if inspecter_contenu_suspect(file_path):
                    try:
                        os.chmod(file_path, stat.S_IWRITE)
                        os.remove(file_path)
                        fichiers_nettoyes += 1
                        print(f"[!] HEURISTIQUE : Contenu malveillant dans {file}")
                    except:
                        pass

            # --- STRATÉGIE C : Quarantaine des Exécutables (Anti-Ransomware) ---
            # Si un .exe est à la racine et pèse moins de 10Mo, il est suspect
            elif ext == '.exe' and root == drive_letter:
                try:
                    taille_mo = os.path.getsize(file_path) / (1024 * 1024)
                    if taille_mo < 10:
                        quarantine_path = file_path + ".quarantaine"
                        os.rename(file_path, quarantine_path)
                        fichiers_nettoyes += 1
                        print(f"[!] QUARANTAINE : Exécutable suspect isolé : {file}")
                except:
                    pass

    # ÉTAPE 3 : Vaccination de Garde
    autorun_path = os.path.join(drive_letter, "autorun.inf")
    if not os.path.exists(autorun_path):
        try:
            os.makedirs(autorun_path)
            # On verrouille le dossier de vaccination au niveau système
            subprocess.run(['attrib', '+s', '+h', '+r', autorun_path], check=False)
        except:
            pass

    return fichiers_nettoyes