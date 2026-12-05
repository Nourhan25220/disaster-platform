"""Inline SVG illustrations (no external assets). Each function returns a single-line SVG string."""
from __future__ import annotations

import config


def _svg(body: str, size: int, cls: str = "") -> str:
    return (f'<svg class="art {cls}" width="{size}" height="{size}" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">'
            + body.replace("\n", "") + "</svg>")


def globe(size: int = 150) -> str:
    return _svg(
        '<defs><radialGradient id="gb" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#60a5fa"/><stop offset=".55" stop-color="#1d4ed8"/><stop offset="1" stop-color="#0b1e4a"/></radialGradient>'
        '<radialGradient id="gh" cx="50%" cy="50%" r="50%"><stop offset=".7" stop-color="#38bdf8" stop-opacity=".0"/><stop offset="1" stop-color="#38bdf8" stop-opacity=".55"/></radialGradient>'
        '<clipPath id="gc"><circle cx="60" cy="60" r="44"/></clipPath></defs>'
        '<circle cx="60" cy="60" r="52" fill="url(#gh)"/><circle cx="60" cy="60" r="44" fill="url(#gb)"/>'
        '<g clip-path="url(#gc)"><g class="spin">'
        '<path d="M22 44c6-8 16-10 22-6 4 3 2 8-3 10-3 2-3 6-8 7-5 1-9-4-11-11z" fill="#22c55e" opacity=".85"/>'
        '<path d="M52 64c6-3 13-1 15 5 2 7-3 16-8 19-4 2-6-4-7-9-1-5-4-12 0-15z" fill="#16a34a" opacity=".85"/>'
        '<path d="M70 34c7-4 17-2 22 3 4 5 0 9-5 9-5 1-7 5-12 3-6-3-10-10-5-15z" fill="#22c55e" opacity=".85"/>'
        '<path d="M84 62c5-2 10 0 11 5 1 4-3 8-7 8-4 0-7-3-6-7 0-3 0-5 2-6z" fill="#16a34a" opacity=".8"/>'
        '<path d="M22 44c6-8 16-10 22-6 4 3 2 8-3 10-3 2-3 6-8 7-5 1-9-4-11-11z" fill="#22c55e" opacity=".85" transform="translate(120 0)"/>'
        '<path d="M52 64c6-3 13-1 15 5 2 7-3 16-8 19-4 2-6-4-7-9-1-5-4-12 0-15z" fill="#16a34a" opacity=".85" transform="translate(120 0)"/></g></g>'
        '<g fill="none" stroke="#bfdbfe" stroke-opacity=".28" stroke-width=".8"><ellipse cx="60" cy="60" rx="44" ry="16"/><ellipse cx="60" cy="60" rx="20" ry="44"/><path d="M60 16v88M16 60h88"/></g>'
        '<ellipse cx="46" cy="40" rx="14" ry="8" fill="#fff" opacity=".12" transform="rotate(-30 46 40)"/>'
        '<circle cx="60" cy="60" r="44" fill="none" stroke="#7dd3fc" stroke-opacity=".6" stroke-width="1.2"/>'
        '<ellipse cx="60" cy="60" rx="56" ry="14" fill="none" stroke="#38bdf8" stroke-opacity=".55" stroke-width="1.2" transform="rotate(-20 60 60)"/>'
        '<circle cx="108" cy="46" r="3" fill="#facc15"/>', size, "float")


def volcano(size: int = 120) -> str:
    return _svg(
        '<defs><linearGradient id="vm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#475569"/><stop offset="1" stop-color="#1e293b"/></linearGradient>'
        '<linearGradient id="vl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fde047"/><stop offset=".5" stop-color="#f97316"/><stop offset="1" stop-color="#dc2626"/></linearGradient>'
        '<radialGradient id="vg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fb923c" stop-opacity=".7"/><stop offset="1" stop-color="#fb923c" stop-opacity="0"/></radialGradient></defs>'
        '<circle cx="60" cy="40" r="30" fill="url(#vg)" class="pulse"/>'
        '<g class="smoke"><circle cx="52" cy="22" r="8" fill="#94a3b8" opacity=".55"/><circle cx="64" cy="14" r="10" fill="#94a3b8" opacity=".45"/><circle cx="76" cy="8" r="7" fill="#94a3b8" opacity=".35"/></g>'
        '<path d="M10 106 L46 42 L74 42 L110 106 Z" fill="url(#vm)"/>'
        '<path d="M46 42 L50 36 L70 36 L74 42 Z" fill="url(#vl)"/>'
        '<path d="M56 42 C54 56 60 62 56 72 C54 80 60 86 58 96 L64 96 C66 84 62 78 66 70 C69 62 64 54 64 42 Z" fill="url(#vl)" class="flow"/>'
        '<path d="M48 54 C46 64 50 70 47 80" stroke="url(#vl)" stroke-width="3" fill="none" stroke-linecap="round" opacity=".9"/>'
        '<g class="spark"><circle cx="50" cy="30" r="2" fill="#fde047"/><circle cx="70" cy="26" r="1.8" fill="#fb923c"/><circle cx="60" cy="24" r="2.2" fill="#fde047"/></g>'
        '<rect x="4" y="104" width="112" height="6" rx="3" fill="#0f172a"/>', size, "float")


def drop(size: int = 120) -> str:
    return _svg(
        '<defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7dd3fc"/><stop offset=".6" stop-color="#2563eb"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient></defs>'
        '<g class="float"><path d="M60 8 C60 8 26 50 26 72 a34 34 0 0 0 68 0 C94 50 60 8 60 8 Z" fill="url(#dg)"/>'
        '<path d="M44 70 C44 80 50 90 60 92" stroke="#e0f2fe" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
        '<ellipse cx="46" cy="58" rx="5" ry="9" fill="#fff" opacity=".35" transform="rotate(20 46 58)"/></g>'
        '<ellipse cx="60" cy="112" rx="26" ry="5" fill="none" stroke="#38bdf8" stroke-opacity=".6" class="ripple"/>'
        '<ellipse cx="60" cy="112" rx="16" ry="3" fill="none" stroke="#38bdf8" stroke-opacity=".4"/>', size)


def quake(size: int = 120) -> str:
    return _svg(
        '<defs><linearGradient id="qg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b45309"/><stop offset="1" stop-color="#451a03"/></linearGradient></defs>'
        '<polyline points="4,34 22,34 30,18 40,52 50,26 58,40 70,34 116,34" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" class="wave"/>'
        '<path d="M6 60 H54 L60 66 L52 74 L62 82 L56 92 L62 114 H6 Z" fill="url(#qg)"/>'
        '<path d="M114 60 H68 L64 68 L72 76 L64 84 L70 94 L66 114 H114 Z" fill="url(#qg)" class="shake"/>'
        '<path d="M60 66 L52 74 L62 82 L56 92 L62 114 L66 114 L64 84 L72 76 L64 68 Z" fill="#f59e0b" opacity=".55"/>', size, "float")


def storm(size: int = 120) -> str:
    return _svg(
        '<defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e8f0"/><stop offset="1" stop-color="#3b82f6"/></linearGradient></defs>'
        '<g class="spin-slow" style="transform-origin:60px 60px"><g fill="none" stroke="url(#sg)" stroke-linecap="round">'
        '<path d="M60 16 C92 16 104 44 94 66 C86 84 62 90 48 80" stroke-width="7"/>'
        '<path d="M60 104 C28 104 16 76 26 54 C34 36 58 30 72 40" stroke-width="7"/>'
        '<path d="M60 34 C80 34 88 52 80 64 C74 74 60 76 52 70" stroke-width="5" opacity=".85"/>'
        '<path d="M60 86 C40 86 32 68 40 56 C46 46 60 44 68 50" stroke-width="5" opacity=".85"/></g></g>'
        '<circle cx="60" cy="60" r="7" fill="#0b1426" stroke="#93c5fd" stroke-width="2"/>'
        '<path d="M96 96 l-6 10 h6 l-4 10 10-14 h-6 l4-6z" fill="#facc15"/>', size)


def fire(size: int = 120) -> str:
    return _svg(
        '<defs><linearGradient id="fg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#dc2626"/><stop offset=".55" stop-color="#f97316"/><stop offset="1" stop-color="#fde047"/></linearGradient></defs>'
        '<g class="flame"><path d="M60 6 C66 28 90 42 90 72 C90 94 76 110 60 110 C44 110 30 94 30 72 C30 58 38 50 44 42 C44 54 50 58 54 58 C50 40 54 22 60 6 Z" fill="url(#fg)"/>'
        '<path d="M60 52 C64 64 74 70 74 84 C74 96 68 104 60 104 C52 104 46 96 46 84 C46 74 56 68 60 52 Z" fill="#fde047" opacity=".9"/>'
        '<path d="M60 76 C62 82 66 86 66 92 C66 98 63 102 60 102 C57 102 54 98 54 92 C54 86 58 82 60 76 Z" fill="#fff7ed"/></g>', size)


CATEGORY_ART = {
    "Earthquakes": quake, "Floods": drop, "Hurricanes & Tornadoes": storm,
    "Wildfires": fire, "Volcanic Eruptions": volcano,
}
CATEGORY_TINT = {  # accent colour per disaster
    "Earthquakes": "#f59e0b", "Floods": "#38bdf8", "Hurricanes & Tornadoes": "#a5b4fc",
    "Wildfires": "#f97316", "Volcanic Eruptions": "#ef4444",
}


def for_category(name: str, size: int = 90) -> str:
    return CATEGORY_ART.get(name, globe)(size)


def banner(name: str) -> str:
    """Wide illustrated banner for a disaster category."""
    tint = CATEGORY_TINT.get(name, "#3b82f6")
    return (f'<div class="banner" style="--tint:{tint}"><div class="banner-art">{for_category(name, 96)}</div>'
            f'<div><h2>{name}</h2><p>Documents, causes, hazards and safety, all taken from the source files.</p></div></div>')
