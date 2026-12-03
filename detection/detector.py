#!/usr/bin/env python3
# Run: py detection/detector.py --demo

from __future__ import annotations

import argparse
from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True)
class PortalCheck:
    url: str
    hostname: str | None
    scheme: str | None
    port: int | None
    trusted_hostname: bool
    trusted_origin: bool
    secure_transport: bool
    warnings: tuple[str, ...]


# Trusted local test hostnames; ports distinguish the two local apps.
# Port 5000 is the legitimate app; port 5001 is the simulated fake portal.
TRUSTED_HOSTNAMES = frozenset({"127.0.0.1", "localhost"})
TRUSTED_PORTAL_ORIGINS = frozenset({("http", "127.0.0.1", 5000), ("http", "localhost", 5000)})


def check_portal(url: str) -> PortalCheck:
    """Check the URL only; this function does not connect to the portal."""
    warnings: list[str] = []
    try:
        parsed = urlsplit(url.strip())
        scheme = parsed.scheme.lower() or None
        hostname = parsed.hostname.lower().rstrip(".") if parsed.hostname else None
        port = parsed.port
    except ValueError:
        parsed = None
        scheme = hostname = port = None
        warnings.append("URL is malformed or contains an invalid port.")

    # check if HTTPS or HTTP
    if parsed is not None:
        if scheme not in {"http", "https"}:
            warnings.append("URL must use http:// or https://.")
        if not hostname:
            warnings.append("URL must include a hostname.")
        elif hostname not in TRUSTED_HOSTNAMES:
            warnings.append(f"Untrusted hostname: {hostname}.")

        if scheme == "http":
            warnings.append("Insecure HTTP: submitted data is not encrypted in transit.")
        elif scheme == "https":
            # HTTPS encrypts traffic; users should still verify the certificate.
            warnings.append("HTTPS is in use; verify the certificate and hostname in the browser.")

        effective_port = port if port is not None else (443 if scheme == "https" else 80)
        # both local apps share a hostname, so compare scheme, host, and port.
        origin_trusted = bool(hostname and scheme and (scheme, hostname, effective_port) in TRUSTED_PORTAL_ORIGINS)
        if hostname and scheme and not origin_trusted:
            warnings.append("Origin does not match the configured legitimate test portal (HTTP on port 5000).")
    else:
        effective_port = None
        origin_trusted = False

    hostname_trusted = bool(hostname and hostname in TRUSTED_HOSTNAMES)
    secure = scheme == "https"
    return PortalCheck(
        url=url,
        hostname=hostname,
        scheme=scheme,
        port=effective_port,
        trusted_hostname=hostname_trusted,
        trusted_origin=origin_trusted,
        secure_transport=secure,
        warnings=tuple(warnings),
    )


def print_report(result: PortalCheck) -> None:
    print(f"Portal: {result.url}")
    print(f"Hostname: {result.hostname or 'unavailable'} ({'trusted' if result.trusted_hostname else 'UNTRUSTED'})")
    print(f"Origin: {result.scheme or 'unknown'}://{result.hostname or 'unknown'}:{result.port or 'unknown'} "
          f"({'trusted test portal' if result.trusted_origin else 'NOT the trusted test portal'})")
    print(f"Transport: {'HTTPS' if result.secure_transport else 'NOT HTTPS'}")
    if result.warnings:
        for warning in result.warnings:
            print(f"WARNING: {warning}")
    else:
        print("No warnings detected.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a captive portal URL; does not connect to it.")
    parser.add_argument("url", nargs="?", help="Portal URL, e.g. http://127.0.0.1:5000")
    parser.add_argument("--demo", action="store_true", help="check local portals on ports 5000 and 5001")
    args = parser.parse_args()

    if args.demo:
        urls = ["http://127.0.0.1:5000", "http://127.0.0.1:5001"]
    elif args.url:
        urls = [args.url]
    else:
        parser.error("provide a URL or use --demo")

    for index, url in enumerate(urls):
        if index:
            print()
        print_report(check_portal(url))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
