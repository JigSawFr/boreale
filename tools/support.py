"""The data of support/ (site/data/support.json), read by build_site.py.

Edited by hand, in the same commit that says so on the page: the Ko-fi goal's
progress (Ko-fi has no public API for it) and each device's state, which goes
wanted/later, next, bought, tested. Its format carries an integer `schema`
(workbench's AGENTS.md, "Formats versionnés"): a newer one, a missing or
unreadable file reads as absent (the page then shows the plain list from the
catalogs, never an error), unknown keys are skipped.
"""
import html
import json
from pathlib import Path

SCHEMA = 1
STATES = ("wanted", "later", "next", "bought", "tested")
# State -> the catalog key of its label.
LABELS = {"wanted": "hw_wanted", "later": "hw_later", "next": "hw_next", "bought": "hw_bought", "tested": "hw_tested"}


def read(path: Path) -> dict | None:
    """The data, or None when it is absent, unreadable or of a newer schema."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict) or not isinstance(data.get("schema"), int) or data["schema"] > SCHEMA:
        return None
    return data


def devices(data: dict | None) -> list[dict]:
    """The devices that can be shown: known id and state, in the file's order."""
    found = []
    for item in (data or {}).get("devices", []):
        if (isinstance(item, dict) and isinstance(item.get("id"), str) and item.get("state") in STATES
                and (isinstance(item.get("name"), str) or isinstance(item.get("name_key"), str))):
            found.append(item)
    return found


def amount(value) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


def goal(data: dict | None) -> dict | None:
    """The Ko-fi goal when it has a target and a raised amount, else None."""
    found = (data or {}).get("goal")
    if not isinstance(found, dict):
        return None
    raised, target = amount(found.get("raised")), amount(found.get("target"))
    if raised is None or not target or not isinstance(found.get("device"), str):
        return None
    return {"device": found["device"], "raised": raised, "target": target,
            "currency": found.get("currency") if isinstance(found.get("currency"), str) else "€"}


def money(value: int, currency: str) -> str:
    return f"{value:,}".replace(",", " ") + " " + currency


def render(data: dict | None, catalog: dict, fallback: str) -> str:
    """The hardware list (and the goal's progress above it). Without usable
    devices, `fallback`: the list written in the page."""
    shown = devices(data)
    if not shown:
        return fallback
    found = goal(data)
    out = []
    if found:
        current = next((d for d in shown if d["id"] == found["device"]), None)
        name = current and (current.get("name") or catalog.get(current["name_key"], ""))
        percent = min(100, found["raised"] * 100 // found["target"])
        text = (catalog["hw_goal"].replace("%raised%", money(found["raised"], found["currency"]))
                .replace("%target%", money(found["target"], found["currency"])).replace("%device%", name or ""))
        out.append(f'<div class="goal"><p>{text}</p>'
                   f'<progress max="{found["target"]}" value="{min(found["raised"], found["target"])}" '
                   f'aria-label="{html.escape(text, quote=True)}">{percent}%</progress></div>')
    out.append('<ol class="hardware">')
    for d in shown:
        name = html.escape(d["name"]) if d.get("name") else "{{" + d["name_key"] + "}}"
        live = " live" if d["state"] in ("next", "bought", "tested") else ""
        out.append(f'<li><div><h3>{name}</h3><p>{{{{hw_{d["id"]}}}}}</p></div>'
                   f'<span class="state{live}">{{{{{LABELS[d["state"]]}}}}}</span></li>')
    out.append("</ol>")
    if data and isinstance(data.get("updated"), str):
        out.append(f'<p class="updated">{catalog["hw_updated"].replace("%date%", html.escape(data["updated"]))}</p>')
    return "\n      ".join(out)
