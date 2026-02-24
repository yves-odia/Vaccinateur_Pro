import customtkinter as ctk
from datetime import datetime
import os
import pystray
from PIL import Image
import threading

# Configuration du design global
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class VaccinateurUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Étape 2 : CONFIGURATION DE L'ICÔNE (À PLACER ICI) ---
        # On calcule le chemin du fichier icon.ico dans le dossier 'ui'
        icon_path = os.path.join(os.path.dirname(__file__), "icon.ico")

        # On vérifie si le fichier existe pour éviter un crash
        if os.path.exists(icon_path):
            # On utilise after(200...) car Windows a besoin d'un petit délai
            # pour appliquer l'icône sur une fenêtre CustomTkinter
            self.after(200, lambda: self.iconbitmap(icon_path))
        # --------------------------------------------------------

        # --- Configuration de la fenêtre ---
        self.title("VACCINATEUR PRO")
        self.geometry("740x540")
        self.configure(fg_color="#0F111A")  # Bleu nuit très sombre (Style Cyber)

        # Police standard Microsoft Windows 11
        self.main_font = ("Segoe UI", 14)
        self.title_font = ("Segoe UI Semibold", 24)

        self.protocol("WM_DELETE_WINDOW", self.withdraw_to_tray)

        # --- HEADER (En-tête) ---
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", padx=30, pady=(30, 10))

        self.title_label = ctk.CTkLabel(
            self.header,
            text="🛡️ Protection Active",
            font=self.title_font,
            text_color="#FFFFFF"
        )
        self.title_label.pack(side="left")

        # --- STATUS CARD (Panneau central) ---
        self.status_card = ctk.CTkFrame(self, fg_color="#1A1C26", corner_radius=15, border_width=1,
                                        border_color="#2D2F3F")
        self.status_card.pack(fill="x", padx=30, pady=10)

        self.status_text = ctk.CTkLabel(
            self.status_card,
            text="SYSTÈME EN ATTENTE",
            font=("Segoe UI Bold", 18),
            text_color="#5E6172"
        )
        self.status_text.pack(pady=(20, 5))

        self.sub_status = ctk.CTkLabel(
            self.status_card,
            text="Prêt à intercepter toute menace USB",
            font=("Segoe UI", 12),
            text_color="#8A8D9F"
        )
        self.sub_status.pack(pady=(0, 20))

        # --- PROGRESS BAR (Style Google) ---
        self.progress_bar = ctk.CTkProgressBar(
            self,
            width=640,
            height=8,
            corner_radius=4,
            progress_color="#0078D4",  # Bleu Microsoft
            fg_color="#2D2F3F"
        )
        self.progress_bar.set(0)
        self.progress_bar.pack(padx=30, pady=20)

        # --- LOGS (Zone d'activité) ---
        self.log_label = ctk.CTkLabel(self, text="JOURNAL D'ACTIVITÉ", font=("Segoe UI Bold", 11), text_color="#5E6172")
        self.log_label.pack(anchor="w", padx=40)

        self.log_box = ctk.CTkTextbox(
            self,
            width=640,
            height=180,
            fg_color="#1A1C26",
            border_width=1,
            border_color="#2D2F3F",
            font=("Consolas", 12),  # Police code pour le côté pro
            text_color="#D1D1D1"
        )
        self.log_box.pack(padx=30, pady=(5, 20))

        # --- FOOTER ---
        # On utilise un Frame pour forcer le texte à rester en bas sans être coupé
        self.footer_frame = ctk.CTkFrame(self, fg_color="transparent", height=40)
        self.footer_frame.pack(side="bottom", fill="x", pady=10)

        self.footer = ctk.CTkLabel(
            self.footer_frame,
            text="ENGINE VERSION 1.0.4 | SECURED BY VACCINATEUR PRO",
            font=("Segoe UI", 10, "bold"),
            text_color="#45485E"
        )
        self.footer.pack(expand=True) # Centre le texte parfaitement

    def withdraw_to_tray(self):
        """Cache la fenêtre et crée l'icône près de l'horloge."""
        self.withdraw()  # Cache la fenêtre principale

        # Charger l'image pour le menu contextuel
        image = Image.open(self.icon_path)
        menu = pystray.Menu(
            pystray.MenuItem("Ouvrir le Vaccinateur", self.show_window),
            pystray.MenuItem("Quitter", self.quit_app)
        )
        self.tray_icon = pystray.Icon("Vaccinateur", image, "Vaccinateur Pro Actif", menu)

        # Lancer l'icône dans un thread séparé
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def show_window(self):
        """Réaffiche la fenêtre et supprime l'icône du tray."""
        if hasattr(self, 'tray_icon'):
            self.tray_icon.stop()
        self.deiconify()  # Réaffiche la fenêtre

    def quit_app(self):
        """Ferme proprement tout le système."""
        if hasattr(self, 'tray_icon'):
            self.tray_icon.stop()
        self.destroy()
        os._exit(0)

    def add_log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_box.insert("end", f" > {timestamp} | {message}\n")
        self.log_box.see("end")

    def set_analyzing(self, drive):
        self.status_text.configure(text=f"ANALYSE : {drive}", text_color="#FFB900")
        self.sub_status.configure(text="Isolation du volume et suppression des scripts suspects...")

    def set_success(self, count):
        self.status_text.configure(text="✅ CLÉ DÉCONTAMINÉE", text_color="#107C10")
        self.sub_status.configure(text=f"Restauration terminée. {count} menaces neutralisées.")

    def set_idle(self):
        self.status_text.configure(text="SYSTÈME EN ATTENTE", text_color="#5E6172")
        self.sub_status.configure(text="Prêt à intercepter toute menace USB")
        self.progress_bar.set(0)