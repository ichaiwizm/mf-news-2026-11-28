"""Small hand-drawn pictograms (24x24 viewBox, stroke style) for each news field."""

S = 'fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"'
F = 'fill="currentColor"'

ICONS = {
    # conflict: shield with impact star
    "conflict": f'<path {S} d="M12 2.5l7.5 3v6c0 5-3.4 8.6-7.5 10-4.1-1.4-7.5-5-7.5-10v-6z"/><path {S} d="M12 7.5l1.2 2.6 2.8.3-2.1 1.9.6 2.8-2.5-1.4-2.5 1.4.6-2.8-2.1-1.9 2.8-.3z"/>',
    "missile": f'<path {S} d="M4 20l5-5M14.5 3.5c3 0 6 3 6 6L12 18l-6-6z"/><path {S} d="M7 13l-3 1 2 2M11 17l-1 3-2-2"/><circle {F} cx="15" cy="9" r="1.6"/>',
    "diplomacy": f'<path {S} d="M3 7h7l3 2.5 3-2.5h5M3 7v7l6 5c.8.6 1.8.6 2.4 0L21 14V7"/><path {S} d="M9 12l2 2M12 11l2 2"/>',
    "dove": f'<path {S} d="M3 14c4 0 6-2 7-5 1.5-4 5-6 9-5l2 1-2 1c1 5-2 10-8 11-3 .5-6-1-8-3z"/><path {S} d="M10 9c-2-1-4-1-6 0"/>',
    "election": f'<rect {S} x="4" y="10" width="16" height="11" rx="1.5"/><path {S} d="M8 10V4h8v6M9 14h6M8 7l3 2 5-5"/>',
    "politics": f'<path {S} d="M3 21h18M5 21V10M9.5 21V10M14.5 21V10M19 21V10M2.5 10L12 3l9.5 7z"/>',
    "protest": f'<rect {S} x="5" y="3" width="14" height="9" rx="1"/><path {S} d="M12 12v9M8 7h8"/>',
    "law": f'<path {S} d="M13 4l6 6M10.5 6.5l6 6M12 5l-4 4M17.5 11.5l-4 4M10 11l-7 7 2 2 7-7M14 21h7"/>',
    "economy": f'<path {S} d="M3 3v18h18"/><path {S} d="M6 16l4-5 3 3 6-7"/><path {S} d="M15 7h4v4"/>',
    "down": f'<path {S} d="M3 3v18h18"/><path {S} d="M6 7l4 5 3-3 6 7"/><path {S} d="M15 16h4v-4"/>',
    "money": f'<circle {S} cx="12" cy="12" r="9"/><path {S} d="M15 8.5c-.6-1-1.7-1.5-3-1.5-1.8 0-3 .9-3 2.3 0 3.2 6 1.8 6 5 0 1.4-1.3 2.4-3.1 2.4-1.4 0-2.6-.6-3.2-1.7M12 5v2M12 17v2"/>',
    "oil": f'<path {S} d="M12 3c3 4.5 6 7.8 6 11a6 6 0 01-12 0c0-3.2 3-6.5 6-11z"/><path {S} d="M9.5 14.5a2.5 2.5 0 002.5 2.5"/>',
    "trade": f'<path {S} d="M2 15h20l-3 5H5zM5 15V9h5v6M10 11h5v4M15 12h4v3M12 9V4"/>',
    "shopping": f'<path {S} d="M5 8h14l-1 13H6zM9 8V6a3 3 0 016 0v2"/>',
    "tech": f'<rect {S} x="6" y="6" width="12" height="12" rx="1.5"/><path {S} d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/><rect {S} x="9.5" y="9.5" width="5" height="5"/>',
    "space": f'<path {S} d="M12 2c3.5 2.5 5 6.5 4 11l-2 3h-4l-2-3c-1-4.5.5-8.5 4-11z"/><circle {S} cx="12" cy="9" r="1.6"/><path {S} d="M8 13l-3 3 1 3 3-2M16 13l3 3-1 3-3-2M10.5 19.5L12 22l1.5-2.5"/>',
    "science": f'<path {S} d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 001.3 2h12.4a1.5 1.5 0 001.3-2L14 9V3"/><path {S} d="M7 15h10"/>',
    "health": f'<path {S} d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
    "virus": f'<circle {S} cx="12" cy="12" r="5"/><path {S} d="M12 2v5M12 17v5M2 12h5M17 12h5M5 5l3.5 3.5M15.5 15.5L19 19M19 5l-3.5 3.5M8.5 15.5L5 19"/>',
    "climate": f'<path {S} d="M10 14.5V5a2 2 0 014 0v9.5a4 4 0 11-4 0z"/><path {S} d="M12 9v7"/><circle {F} cx="12" cy="17.5" r="1.8"/>',
    "leaf": f'<path {S} d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15zM5 19l8-8"/>',
    "quake": f'<path {S} d="M2 12h4l2-6 3 12 3-9 2 5 2-2h4"/>',
    "flood": f'<path {S} d="M2 16c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5M2 20c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5M5 12V7l7-4 7 4v5"/>',
    "storm": f'<path {S} d="M6 15a4 4 0 01-.5-8 5.5 5.5 0 0110.6-1.5A4 4 0 0118 15"/><path {S} d="M12 12l-2.5 4.5h4L11 21"/>',
    "fire": f'<path {S} d="M12 2c1 4 5 5.5 5 11a5 5 0 01-10 0c0-2.5 1.2-4 2.5-5 0 2 .8 3 1.8 3.4C11 8.5 11 5 12 2z"/>',
    "snow": f'<path {S} d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 4l3 2 3-2M9 20l3-2 3 2"/>',
    "accident": f'<path {S} d="M12 3l10 18H2z"/><path {S} d="M12 10v5"/><circle {F} cx="12" cy="18" r="1.2"/>',
    "plane": f'<path {S} d="M10.5 4.5a1.5 1.5 0 013 0V9l8 5v2l-8-2.5V18l2.5 2v1.5L12 20.5l-4 1V20l2.5-2v-4.5L2.5 16v-2l8-5z"/>',
    "football": f'<circle {S} cx="12" cy="12" r="9.5"/><path {S} d="M12 7.5l4 3-1.5 4.5h-5L8 10.5zM12 7.5V3M16 10.5l4.5-1.5M14.5 15l2.5 4M9.5 15L7 19M8 10.5L3.5 9"/>',
    "rugby": f'<ellipse {S} cx="12" cy="12" rx="9.5" ry="5.5" transform="rotate(-35 12 12)"/><path {S} d="M9 15l6-6M10 11l1 1M12 9.5l1 1M11.5 13l1 1"/>',
    "cricket": f'<path {S} d="M4 20l2 2 10-10-2-2zM14 10l5-5-2-2-5 5"/><circle {S} cx="18.5" cy="18.5" r="2.5"/>',
    "tennis": f'<circle {S} cx="12" cy="12" r="9.5"/><path {S} d="M5 5.5c3.5 3.5 3.5 9.5 0 13M19 5.5c-3.5 3.5-3.5 9.5 0 13"/>',
    "racing": f'<path {S} d="M5 21V3"/><path d="M5 3h15v10H5z" fill="none" stroke="currentColor" stroke-width="1.9"/><path {F} d="M5 3h3.75v3.33H5zM12.5 3h3.75v3.33H12.5zM8.75 6.33h3.75v3.33H8.75zM16.25 6.33H20v3.33h-3.75zM5 9.66h3.75V13H5zM12.5 9.66h3.75V13H12.5z"/>',
    "trophy": f'<path {S} d="M7 3h10v6a5 5 0 01-10 0zM7 5H3c0 3 1.5 5 4 5M17 5h4c0 3-1.5 5-4 5M12 14v4M8 21h8M9 18h6"/>',
    "boxing": f'<path {S} d="M6 10a5 5 0 015-5h3a5 5 0 015 5v3a4 4 0 01-4 4H9a3 3 0 01-3-3z"/><path {S} d="M8 17v4h9v-4M11 9h4"/>',
    "golf": f'<path {S} d="M10 21V3l8 4-8 4"/><path {S} d="M5 21c0-1.5 3-2.5 7-2.5s7 1 7 2.5"/>',
    "culture": f'<rect {S} x="3" y="6" width="18" height="14" rx="1.5"/><path {S} d="M3 10h18M7 6l2 4M12 6l2 4M17 6l2 4"/>',
    "music": f'<path {S} d="M9 18V5l11-2v13"/><circle {S} cx="6.5" cy="18" r="2.5"/><circle {S} cx="17.5" cy="16" r="2.5"/>',
    "death": f'<path {S} d="M12 21V11M9 14l3-3 3 3M8 8a4 4 0 018 0c0 2-4 3-4 3s-4-1-4-3z"/>',
    "religion": f'<path {S} d="M12 2v20M7 7h10"/>',
    "royal": f'<path {S} d="M3 18h18l-1.5-10-4.5 4-3-6-3 6-4.5-4z"/><path {S} d="M4 21h16"/>',
    "people": f'<circle {S} cx="9" cy="8" r="3.5"/><path {S} d="M2.5 21c0-4 3-6.5 6.5-6.5s6.5 2.5 6.5 6.5"/><circle {S} cx="17" cy="9" r="2.8"/><path {S} d="M16 14.5c3 0 5.5 2 5.5 5.5"/>',
    "migration": f'<path {S} d="M3 12h15M13 6l6 6-6 6"/><path {S} d="M3 6h5M3 18h5"/>',
    "energy": f'<path {S} d="M13 2L5 14h6l-1 8 8-12h-6z"/>',
    "ship": f'<path {S} d="M3 15l2 5h14l2-5zM6 15V9h12v6M12 9V4M9 6h6"/>',
    "car": f'<path {S} d="M3 16v-4l2.5-5h13l2.5 5v4zM3 16v3h3v-3M18 16v3h3v-3"/><circle {F} cx="7" cy="13" r="1.3"/><circle {F} cx="17" cy="13" r="1.3"/>',
    "food": f'<path {S} d="M12 21c-4.5 0-8-3.5-8-8h16c0 4.5-3.5 8-8 8zM8 9c0-2 2-2 2-4M12 9c0-2 2-2 2-4M16 9c0-2 2-2 2-4"/>',
    "media": f'<rect {S} x="3" y="4" width="18" height="16" rx="1.5"/><path {S} d="M7 8h10M7 12h10M7 16h6"/>',
    "nuclear": f'<circle {F} cx="12" cy="12" r="2"/><path {S} d="M12 12L7 3.5a10 10 0 00-5 8.5h10zM12 12l5-8.5a10 10 0 015 8.5H12zM12 12l-5 8.5a10 10 0 0010 0z"/>',
}


def icon(name, size=16, color="#222"):
    body = ICONS.get(name, ICONS["media"])
    return f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" style="color:{color}">{body}</svg>'
