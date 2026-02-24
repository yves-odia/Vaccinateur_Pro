import subprocess
import os


def set_read_only(drive_letter, state=True):
    """
    Bascule la clé USB en mode Lecture Seule (True) ou Normal (False).
    Ceci utilise Diskpart, l'outil de gestion de disque de Windows.
    """
    action = "set" if state else "clear"
    # Préparation de la commande Diskpart
    # On enlève le ':' de la lettre (ex: 'E:' devient 'E')
    letter_clean = drive_letter.replace(":", "")

    script = f"select volume {letter_clean}\nattributes disk {action} readonly"

    try:
        # Exécution de diskpart en mode silencieux
        process = subprocess.run(
            ['diskpart'],
            input=script,
            text=True,
            capture_output=True,
            check=True
        )
        if "attributs de disque ont été définis" in process.stdout or "succeeded" in process.stdout.lower():
            print(f"[SECURITY] Mode Lecture Seule {action.upper()} sur {drive_letter}")
            return True
        else:
            print(f"[SECURITY] Échec du verrouillage : {process.stdout}")
            return False
    except Exception as e:
        print(f"[SECURITY] Erreur critique Diskpart : {e}")
        return False


def kill_explorer():
    """Interrompt l'explorateur pour bloquer toute exécution automatique de scripts."""
    print("[SECURITY] Neutralisation de l'explorateur Windows...")
    subprocess.run(["taskkill", "/f", "/im", "explorer.exe"], capture_output=True)


def restart_explorer():
    """Relance l'explorateur une fois le nettoyage terminé."""
    print("[SECURITY] Restauration de l'interface utilisateur...")
    subprocess.Popen(["explorer.exe"])