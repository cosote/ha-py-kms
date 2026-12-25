# py-kms

Dieses Add-on betreibt [py-kms](https://github.com/Py-KMS-Organization/py-kms),
einen in Python geschriebenen KMS-Server-Emulator, auf Home Assistant.

> **Lizenzhinweis:** py-kms ersetzt keine Lizenz. Setze es nur für Produkte ein,
> für die du gültige Volumenlizenzen hast, oder in Testumgebungen. Ein offizieller
> KMS-Host von Microsoft ist es nicht.

## Einrichtung

1. Add-on installieren und starten.
2. Im Protokoll muss `TCP server listening at 0.0.0.0 on port 1688` stehen.
3. **Weboberfläche öffnen** zeigt alle Clients, die sich gemeldet haben.

Clients erreichen den Server über die IP-Adresse von Home Assistant und Port 1688.
Wie sie eingerichtet werden, steht in der
[py-kms-Dokumentation](https://py-kms.readthedocs.io/en/latest/).

## Optionen

| Option | Standard | Bedeutung |
| --- | --- | --- |
| `epid` | leer | Feste ePID. Leer: wird zufällig erzeugt. |
| `lcid` | `1033` | Sprachkennung für zufällige ePIDs (Deutsch: `1031`). |
| `client_count` | `26` | Gemeldete Client-Anzahl. Windows erwartet mindestens 25, Windows Server und Office mindestens 5. |
| `activation_interval` | `120` | Minuten bis zum nächsten Versuch nicht aktivierter Clients. |
| `renewal_interval` | `10080` | Minuten bis zur Erneuerung aktivierter Clients (7 Tage). |
| `hwid` | `RANDOM` | 16 Hex-Zeichen oder `RANDOM` (bei jedem Start neu). |
| `log_level` | `INFO` | Ausführlichkeit des Protokolls. |

Den Port nach außen änderst du im Abschnitt **Netzwerk**.

## Sicherheit

- Port 1688 hat keine Anmeldung. Gib ihn nur im lokalen Netz frei, nie im Internet.
- Die Weboberfläche ist nur über Home Assistant erreichbar.
- KMS-Server und Weboberfläche laufen ohne root-Rechte.

## Daten und Backup

Die Clientliste liegt in `/data/db/pykms_database.db` und ist Teil des
Home-Assistant-Backups. Während des Backups ist das Add-on kurz gestoppt.

## Fehlersuche

- **Client erreicht den Server nicht:** Unter Windows
  `Test-NetConnection <IP> -Port 1688` ausführen.
- **Harmlose Warnungen im Protokoll:**
  - `IPv4 [0.0.0.0] can't be dualstack`
  - `Module 'tzlocal' or 'pytz' not available`: Die Anfragezeit steht dann in UTC.
  - `Too many clients ! Fixed with 10`: py-kms passt die Anzahl für Office und
    Windows Server selbst an.
- **Regelmäßige Verbindungen von `127.0.0.1`:** Das ist die Zustandsprüfung,
  die alle 5 Minuten läuft.
