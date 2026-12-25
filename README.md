# py-kms für Home Assistant

Repository mit einem Home-Assistant-Add-on (seit 2026 „App“ genannt) für
[py-kms](https://github.com/Py-KMS-Organization/py-kms). Unterstützt `amd64` und
`aarch64`. Voraussetzung ist eine Installation mit Supervisor, also Home Assistant OS.

## Installation

### Über GitHub

[![Repository zu Home Assistant hinzufügen](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fcosote%2Fha-py-kms)

Oder von Hand:

1. **Einstellungen → Apps → App Store** öffnen und im Menü oben rechts
   **Repositories** wählen.
2. `https://github.com/cosote/ha-py-kms` eintragen.
3. **py-kms** installieren.

### Lokal

1. Das Add-on **Samba** oder **SSH** in Home Assistant installieren.
2. Den Ordner `pykms` in die Freigabe `local_apps` kopieren (ältere Versionen: `addons`).
3. Im App Store im Menü oben rechts nach Updates suchen.
4. **py-kms** unter den lokalen Apps installieren.

Home Assistant baut das Image bei der Installation selbst. Das dauert je nach Gerät
einige Minuten und braucht Internetzugang.

> py-kms ersetzt keine Lizenz. Nur für Produkte mit gültiger Volumenlizenz oder für
> Testumgebungen einsetzen.

Optionen und Hinweise stehen in der [Dokumentation](pykms/DOCS.md).

## py-kms aktualisieren

In [pykms/Dockerfile](pykms/Dockerfile) `PYKMS_VERSION` und `PYKMS_COMMIT` anpassen,
dann in [pykms/config.yaml](pykms/config.yaml) `version` erhöhen.
