import time
import sys
from core.sentinel import USBSentinel
from core.security import set_read_only, kill_explorer, restart_explorer
from core.cleaner import deep_clean
from ui.interface import VaccinateurUI  # <--- On importe notre nouvelle UI

# On crée une instance globale de l'interface
app = VaccinateurUI()


def reaction_securite(lettre_lecteur):
    # Changement d'état visuel
    app.set_analyzing(lettre_lecteur)
    app.add_log(f"Nouveau support détecté sur {lettre_lecteur}")
    app.progress_bar.set(0.1)

    # 1. PARALYSIE
    app.add_log("Neutralisation de l'explorateur Windows...")
    kill_explorer()
    app.progress_bar.set(0.3)

    # 2. ISOLATION
    set_read_only(lettre_lecteur, state=True)
    app.add_log(f"Cordon sanitaire appliqué sur {lettre_lecteur}")
    app.progress_bar.set(0.5)

    # 3. NETTOYAGE
    set_read_only(lettre_lecteur, state=False)
    app.add_log("Scan profond et restauration des attributs...")
    nb = deep_clean(lettre_lecteur)
    app.progress_bar.set(0.9)

    # 4. LIBÉRATION
    restart_explorer()
    app.set_success(nb)
    app.progress_bar.set(1.0)
    app.add_log(f"Procédure terminée avec succès.")

    # Retour à l'état normal après 10 secondes
    app.after(10000, app.set_idle)


def main():
    print("[SYSTEM] Lancement de l'interface graphique...")

    # Initialisation de la sentinelle
    sentinel = USBSentinel(callback_function=reaction_securite)

    try:
        sentinel.start()
        # Lancement de la fenêtre principale
        app.mainloop()
    except KeyboardInterrupt:
        # On capture l'arrêt manuel proprement
        pass
    finally:
        # On s'assure que tout est coupé avant de quitter
        print("[SYSTEM] Fermeture sécurisée des modules...")
        sentinel.stop()
        sys.exit(0)

if __name__ == "__main__":
    main()