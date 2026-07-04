import http.server
import socketserver
import os
import time
import json
from ua_parser import user_agent_parser

# --- CONFIGURATION INTERFACE ---
PORT = 8081  # Port de surveillance défensive
G = "\033[92m"; B = "\033[94m"; R = "\033[91m"; W = "\033[0m"; Y = "\033[93m"; C = "\033[96m"
D = "\033[2m"

os.system("clear")

# --- HIGH-CONTRAST DARK/BRIGHT HARSH CYBER BANNER (DEFENSIVE VERSION) ---
print(f"""{D}☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠
{G}   ▗▄▄▄▖ ▗▄▄▄▖ ▗▄▄▄▖ ▗▄▄▄▖ ▗▄▄▄ ▖     {C}      .·:*¨     ¨*:·.
{G}   ▐▛   ▘▐▛   ▘ ▐▛   ▘ ▐▛   ▘ ▐▛  ▜▖     {C}    .·    \     /    ·.
{G}   ▐▛▀▀▖ ▐▛▀▀▖ ▐▛▀▀▖ ▐▛▀▀▖ ▐▛   ▜▖  {C}   _     _ \_ _/ _     _
{G}   ▐▛    ▐▛▄▄▖ ▐▛▄▄▖ ▐▛▄▄▖ ▐▛▄▄▄▛▘  {C}  (_\___/_) ( ) (_\___/_)
{D}────────────────────────────────────{C}     _/_ \_  |_|  _/_ \_
{W}   [»] SHIELD AUTOMATION & MITIGATION {C}    (_/   \_)     (_/   \_)
{D}☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠☠
{C}          __     __
         /  \___/  \\
        |  [✖] [✖]  |   {Y}     ▗▖   ▗▖ ▗▄▄▄▖ ▗▄▄▄▖ ▗▖ ▗▖ ▗▄▄▄▖
        |     ▄     |   {Y}     ▐▛▖ ▗▜▌ ▐▛  ▘ ▐▛  ▘ ▐▛▖▐▌ ▐▛  ▘
         \  [===]  /    {Y}     ▐▛▘ SHIELD ▘▐▌ ▐▛▀▀▖ ▐▛▀▀▖ ▐▛▜▖▐▌ ▐▛▀▀▖
          \_______/     {Y}     ▐▌   ▐▌ ▐▌▄▄▖ ▐▌▄▄▖ ▐▌ ▜▜▌ ▐▌▄▄▖
{D}────────────────────────────────────────────────────────────
{G}  [+] DEFENSE SYSTEM MODULE FOR PFE AUDIT
{D}────────────────────────────────────────────────────────────{W}""")

print(f"""{D}[LOG] {W}Initializing Real-Time Traffic Analysis Engine...
{D}[LOG] {C}Deploying Content Security Policy (CSP) enforcement rules.
{D}[LOG] {G}Active Shield monitoring input nodes for Data Exfiltration.
{D}────────────────────────────────────────────────────────────{W}""")


class NebulaShieldWAF(http.server.BaseHTTPRequestHandler):
    """Pare-feu Applicatif (WAF) simulant la détection et le blocage d'exfiltration."""

    def enforce_security_headers(self):
        """Injecte les en-têtes de sécurité requis par les normes OWASP."""
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-XSS-Protection", "1; mode=block")
        # Restreint radicalement l'accès aux capteurs et l'envoi de données
        self.send_header("Content-Security-Policy", "default-src 'self'; camera 'none'; geolocation 'none';")

    def do_POST(self):
        """Intercepte et analyse les requêtes POST suspectes."""
        content_len = int(self.headers['Content-Length'])
        raw_body = self.rfile.read(content_len)
        ts = int(time.time())
        
        client_ip = self.client_address[0]
        user_agent = self.headers.get('User-Agent', 'Unknown')
        
        # Initialisation du rapport de menace
        threat_detected = False
        mitigation_action = "ALLOWED"
        alert_reasons = []

        try:
            payload = json.loads(raw_body.decode())
            data_type = payload.get('t', 'UNKNOWN')
            
            # Heuristique 1 : Détection d'exfiltration de médias
            if data_type in ['PHOTO_CAPTURE', 'VID_CAPTURE']:
                threat_detected = True
                alert_reasons.append("Tentative d'accès non autorisé aux capteurs physiques (Caméra/Microphone)")
            
            # Heuristique 2 : Détection de moissonnage de credentials
            if data_type == 'AUTH_CREDENTIAL':
                threat_detected = True
                alert_reasons.append("Interception de schéma d'authentification non chiffré")
                
        except Exception:
            # Payload malformé ou brut
            data_type = "RAW_DATA"
            if b"base64" in raw_body or b"data:image" in raw_body:
                threat_detected = True
                alert_reasons.append("Payload asynchrone suspect contenant des chaînes Base64 massives")

        # Analyse de la vulnérabilité du client (OSINT passif)
        parsed_ua = user_agent_parser.Parse(user_agent)
        browser = parsed_ua['user_agent']['family']
        os_family = parsed_ua['os']['family']

        # --- LOG DU DASHBOARD DÉFENSIF ---
        if threat_detected:
            mitigation_action = "BLOCKED / DROP PACKET"
            print(f"\n{R}▗▄▄▄  ▗▄▄▄▖ ▗▄▄▄▖ ▗▄▄▄▖ ▗▄▄▄▖ ▗▄▄▄▖    ▗▖ ▗▖ ▗▄▄▄▖  ▗▄▄▖ ▐▌")
            print(f"▐▌ ▐▌ ▐▌    ▐▌    ▐▌    ▐▌    ▐▌       ▐▌ ▐▌ ▐▌    ▐▌   ▘▐▌")
            print(f"▐▛▀▚▖ ▐▛▀▀▖ ▐▛▀▀▖ ▐▛▀▀▖ ▐▛▀▀▖ ▐▛▀▀▖    ▐▛▀▜▌ ▐▛▀▀▖ ▐▌    ▐▌")
            print(f"▐▌ ▐▌ ▐▌▄▄▖ ▐▌    ▐▌▄▄▖ ▐▌    ▐▌▄▄▖    ▐▌ ▐▌ ▐▌▄▄▖ ▜▄▄▄▖ ▗▖")
            print(f"                                                    ▝▘{W}")
            print(f"{D}────────────────────────────────────────────────────────────{W}")
            print(f"{R}[ALERTE INTERCEPTION]{W} Source IP: {C}{client_ip}{W}")
            print(f"{Y}Environnement Client :{W} {os_family} | Navigateur : {browser}")
            print(f"{Y}Type de Vecteur détecté :{W} {data_type}")
            print(f"{R}Motifs de l'anomalie :{W}")
            for reason in alert_reasons:
                print(f"  ➔ {reason}")
            print(f"{R}ACTION SÉCURITÉ :{W} {G}{mitigation_action}{W}")
            print(f"{D}────────────────────────────────────────────────────────────{W}")
            
            # Réponse 403 Forbidden en cas d'attaque détectée
            self.send_response(403)
            self.send_header("Content-Type", "application/json")
            self.enforce_security_headers()
            self.end_headers()
            self.wfile.write(json.dumps({"status": "Access Denied", "reason": "Security Policy Violation"}).encode())
        else:
            # Flux normal
            print(f"{G}[TRAFIC PROPRE]{W} POST {data_type} depuis {client_ip} ({browser}) - {G}Autorisé{W}")
            self.send_response(200)
            self.enforce_security_headers()
            self.end_headers()

    def do_GET(self):
        """Simule une interception transparente et sécurise l'accès."""
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.enforce_security_headers()
        self.end_headers()
        
        # Interface de secours sécurisée affichée par l'Anti-Tool
        secure_html = """
        <html>
        <body style="background:#050505; color:#00ff00; font-family:monospace; padding:50px; text-align:center;">
            <h1>🛡️ NEBULA ACTIVE SHIELD INITIALIZED 🛡️</h1>
            <p style="color:#888;">Traffic routing through secure inspection layer. Security headers injected.</p>
        </body>
        </html>
        """
        self.wfile.write(secure_html.encode())

    def log_message(self, *args): 
        return  # Désactive les logs HTTP par défaut pour garder le design propre

if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    print(f"Shield Monitoring active on: {G}http://127.0.0.1:{PORT}{W}\n")
    try:
        with socketserver.TCPServer(("", PORT), NebulaShieldWAF) as server:
            server.serve_forever()
    except KeyboardInterrupt:
        print(f"\n{R}[-] SHUTDOWN : {W}Désactivation des contre-mesures.")
