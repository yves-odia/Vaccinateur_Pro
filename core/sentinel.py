import wmi
import threading
import pythoncom  # <--- Ajout crucial pour la gestion des threads Windows


class USBSentinel:
    def __init__(self, callback_function):
        self.callback = callback_function
        self.running = False

    def _monitor_logic(self):
        # ÉTAPE CRUCIALE : Initialiser le contexte COM pour ce thread
        pythoncom.CoInitialize()

        try:
            print("[SENTINEL] Initialisation du watcher WMI...")
            watcher = wmi.WMI().Win32_VolumeChangeEvent.watch_for(EventType=2)

            while self.running:
                try:
                    # On attend l'événement (timeout de 2 secondes pour rester réactif)
                    usb_event = watcher(timeout_ms=2000)
                    drive_letter = usb_event.DriveName

                    if drive_letter:
                        print(f"[SENTINEL] Alerte : Support détecté sur {drive_letter}")
                        self.callback(drive_letter)
                except wmi.x_wmi_timed_out:
                    # C'est normal, on boucle si aucune clé n'est insérée
                    continue
                except Exception as e:
                    print(f"[-] Erreur interne Sentinel : {e}")

        finally:
            # Nettoyage proprement dit à la fermeture du thread
            pythoncom.CoUninitialize()

    def start(self):
        """Lance la surveillance dans un thread séparé."""
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._monitor_logic, daemon=True)
            self.thread.start()
            print("[SENTINEL] Le bouclier de détection est actif.")

    def stop(self):
        """Arrête la surveillance."""
        self.running = False