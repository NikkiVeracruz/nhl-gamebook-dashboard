"""Recheck a changed saved NHL report for the exact game ID and report type."""
import requests
from monitor import report_url, verified_report


def verify_report(league, game, field, url):
    kind = {"gs_url": "GS", "es_url": "ES"}.get(field)
    if league != "NHL" or kind is None or url != report_url(game["id"], kind):
        return False
    with requests.Session() as session:
        return verified_report(session, url, kind, game["id"])
