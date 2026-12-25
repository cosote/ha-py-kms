FROM ghcr.io/home-assistant/base:3.23

# py-kms v1.0.1. Der Commit-Hash legt den Inhalt eindeutig fest.
ARG PYKMS_VERSION=v1.0.1
ARG PYKMS_COMMIT=b0e1615dec06293c927625006a99e6ec54a001aa

WORKDIR /opt/py-kms

# pytz fehlt absichtlich: Damit protokolliert py-kms 1.0.1 UTC-Zeiten als Ortszeit
RUN \
    apk add --no-cache python3 py3-packaging sqlite-libs \
    && apk add --no-cache --virtual .build-deps git py3-pip \
    && git init -q /tmp/src \
    && git -C /tmp/src fetch -q --depth 1 \
        https://github.com/Py-KMS-Organization/py-kms.git "${PYKMS_COMMIT}" \
    && git -C /tmp/src checkout -q FETCH_HEAD \
    && cp -r /tmp/src/py-kms/. /tmp/src/LICENSE /opt/py-kms/ \
    && printf '%s\n%s\n' "${PYKMS_COMMIT}" "${PYKMS_VERSION}" > VERSION \
    && pip3 install --no-cache-dir --break-system-packages \
        -r /tmp/src/docker/docker-py3-kms/requirements.txt \
    # Die Oberfläche nutzt absolute Links, die unter Ingress ins Leere laufen
    && sed -i \
        -e "s#href=\"/\"#href=\"{{ url_for('root') }}\"#g" \
        -e "s#href=\"/license\"#href=\"{{ url_for('license') }}\"#g" \
        -e "s#href=\"/products\"#href=\"{{ url_for('products') }}\"#g" \
        templates/*.html \
    && ! grep -nE '(href|src|action)="/' templates/*.html \
    && adduser -S -D -H -s /sbin/nologin pykms \
    && apk del --no-cache .build-deps \
    && rm -rf /tmp/src

COPY rootfs /

RUN chmod a+x \
    /etc/s6-overlay/s6-rc.d/init-pykms/run \
    /etc/s6-overlay/s6-rc.d/pykms/run \
    /etc/s6-overlay/s6-rc.d/pykms/finish \
    /etc/s6-overlay/s6-rc.d/webui/run

# Jede Prüfung erscheint als Verbindung im Protokoll, daher nur alle 5 Minuten
HEALTHCHECK --interval=5m --timeout=5s --start-period=30s \
    CMD nc -z 127.0.0.1 1688

ARG BUILD_VERSION=dev
ARG BUILD_ARCH=amd64
LABEL \
    io.hass.version="${BUILD_VERSION}" \
    io.hass.type="app" \
    io.hass.arch="${BUILD_ARCH}"
