"""
WhatsApp OTP Spam - Main Script
Kirim OTP dari berbagai sumber ke nomor target
Author: afry-123
"""

import os
import sys
import platform
from colorama import Fore, Style, Back, init

# Initialize colorama
init(autoreset=True)

# Add core to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.whatsapp_spam import WhatsAppSpam
from core.utils import clear_screen, print_banner, print_menu


class WhatsAppSpamApp:
    def __init__(self):
        self.whatsapp = WhatsAppSpam()
        self.running = True

    def show_menu(self):
        """Display main menu"""
        clear_screen()
        print_banner()
        print_menu()

    def handle_option(self, option):
        """Handle menu option"""
        if option == '1':
            self.whatsapp.start_spam()
        elif option == '2':
            self.show_about()
        elif option == '3':
            self.show_settings()
        elif option == '0':
            self.exit_app()
        else:
            print(Fore.RED + "❌ Opsi tidak valid!")
            input(Fore.CYAN + "Tekan Enter untuk melanjutkan...")

    def show_about(self):
        """Show about information"""
        clear_screen()
        print(Fore.CYAN + "=" * 70)
        print(Fore.CYAN + " " * 15 + "WhatsApp OTP Spam v1.0")
        print(Fore.CYAN + "=" * 70)
        print(Fore.WHITE + """
📱 Tool untuk mengirim OTP dari berbagai sumber ke nomor target

👨‍💻 Author: afry-123
📅 Release: 2026-05-16
🌐 Repository: https://github.com/afry-123/WhatsApp_Spam
📜 License: MIT

⚠️ DISCLAIMER:
Tool ini hanya untuk tujuan edukatif dan testing keamanan.
Penggunaan untuk tujuan jahat adalah ILEGAL dan tanggung jawab pengguna.

✅ Features:
  • 16+ OTP services supported
  • Multi-threading untuk kecepatan maksimal
  • Auto format nomor telepon
  • Real-time statistics
  • User-friendly interface

📊 Performance:
  • Speed: ~200-300 requests/detik
  • Success Rate: 50-80%
  • Max Requests: 1,600 per session
""")
        print(Fore.CYAN + "=" * 70)
        input(Fore.YELLOW + "Tekan Enter untuk kembali ke menu...")

    def show_settings(self):
        """Show settings"""
        clear_screen()
        print(Fore.CYAN + "=" * 70)
        print(Fore.CYAN + " " * 20 + "⚙️ Settings")
        print(Fore.CYAN + "=" * 70)
        print(Fore.WHITE + """
1. Max Workers (Thread): 10
   - Ubah jumlah worker thread
   - Recommended: 5-20
   - Max: 50 (risiko IP ban)

2. Request Timeout: 5 detik
   - Ubah timeout per request
   - Min: 3 detik
   - Max: 30 detik

3. Auto Retry: Enabled
   - Otomatis retry jika gagal
   - Max retries: 3

4. Proxy Support: Coming Soon
   - Use proxy untuk anonymity
   - Support: SOCKS5, HTTP, HTTPS

5. Logging: Coming Soon
   - Log semua aktivitas
   - Save ke file: whitespam.log
""")
        print(Fore.CYAN + "=" * 70)
        print(Fore.YELLOW + "Settings editing akan tersedia di v1.1")
        input(Fore.YELLOW + "Tekan Enter untuk kembali ke menu...")

    def exit_app(self):
        """Exit application"""
        clear_screen()
        print(Fore.CYAN + "=" * 70)
        print(Fore.GREEN + """
✅ Terima kasih telah menggunakan WhatsApp OTP Spam!

⭐ Jangan lupa:
   • Star repository di GitHub
   • Fork untuk personal use
   • Share ke teman-teman

📞 Report bugs: https://github.com/afry-123/WhatsApp_Spam/issues

Made with ❤️ by afry-123
""")
        print(Fore.CYAN + "=" * 70)
        sys.exit(0)

    def run(self):
        """Main application loop"""
        while self.running:
            try:
                self.show_menu()
                option = input(Fore.MAGENTA + "\n▶ Pilih menu (0-3): " + Fore.GREEN).strip()
                self.handle_option(option)
            except KeyboardInterrupt:
                print(Fore.RED + "\n\n❌ Program dihentikan oleh user!")
                self.exit_app()
            except Exception as e:
                print(Fore.RED + f"\n❌ Error: {str(e)}")
                input(Fore.YELLOW + "Tekan Enter untuk melanjutkan...")


def main():
    """Entry point"""
    try:
        app = WhatsAppSpamApp()
        app.run()
    except Exception as e:
        print(Fore.RED + f"Fatal Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
