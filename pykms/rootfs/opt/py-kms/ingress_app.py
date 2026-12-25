"""Startet die py-kms-Weboberfläche hinter dem Home-Assistant-Ingress."""

from pykms_WebUI import app

# Feste Adresse des Supervisors. Nur er hat den Benutzer vorher angemeldet.
INGRESS_PROXY = "172.30.32.2"


class IngressMiddleware:
    def __init__(self, wsgi_app):
        self.wsgi_app = wsgi_app

    def __call__(self, environ, start_response):
        if environ.get("REMOTE_ADDR") != INGRESS_PROXY:
            start_response("403 Forbidden", [("Content-Type", "text/plain")])
            return [b"Forbidden\n"]
        # url_for() stellt SCRIPT_NAME voran, damit Links unter Ingress stimmen
        environ["SCRIPT_NAME"] = environ.get("HTTP_X_INGRESS_PATH", "").rstrip("/")
        return self.wsgi_app(environ, start_response)


app.wsgi_app = IngressMiddleware(app.wsgi_app)
