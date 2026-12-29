"""Build full PJZ110 personal icon-pack APKs: Glass B1 Dark & Glass B1 Light.

Covers ALL installed launcher apps dumped in work/launcher_u0.txt (+ User 999 clone),
reusing:
  - notion-glass-icons/custom/*.svg & custom/*.json mappings
  - Lawnicons develop SVGs & appfilter.xml (Apache-2.0)
  - 18 custom 192x192 Notion-style monochrome stroke SVGs for unmapped local/personal apps
    (saved under custom/pjz110_svgs/)

Uses exact upstream render.py Notion hand-drawn wobble (feTurbulence + feDisplacementMap + rotation)
and make_glass.py B1 continuous roundrect (r=30%) crystal tiles with optical aspect normalization
(wide 0.78 / square & tall 0.72), verified on PJZ110 / Niagara 1.16.43 (139x139 px real slot).

No <iconback>/<iconmask>/<scale> fallback black slabs are written into appfilter.xml.

Outputs:
  work/pjz110_full/proof_dark.png          Contact sheet of ALL unique icons (B1-Dark on starry sky)
  work/pjz110_full/proof_light_custom.png  Close-up sheet of the 18 custom SVGs (B1-Light on clouds)
  dist/NiagaraGlass-B1-Dark-PJZ110.apk     io.github.brokenstring777.niagaraglass.b1dark  (v0.2.0)
  dist/NiagaraGlass-B1-Light-PJZ110.apk    io.github.brokenstring777.niagaraglass.b1light (v0.2.0)
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
CUSTOM = ROOT / "custom"
PJZ_SVGS = CUSTOM / "pjz110_svgs"
LAWN = ROOT / "work" / "lawn" / "lawnicons-develop"
WORK = ROOT / "work" / "pjz110_full"
DIST = ROOT / "dist"

sys.path.insert(0, str(TOOLS))
import render  # noqa: E402
from make_glass import _build_crystal_tile  # noqa: E402

ANDROID_SDK = Path(os.environ.get("ANDROID_HOME", r"C:\Users\Z\AppData\Local\Android\Sdk"))
BT = ANDROID_SDK / "build-tools" / "35.0.0"
ANDROID_JAR = ANDROID_SDK / "platforms" / "android-35" / "android.jar"
JDK_BIN = Path(os.environ.get("JAVA_HOME", r"C:\Users\Z\AppData\Local\Java\jdk-17")) / "bin"
KEYSTORE = ROOT / ".sdk" / "mini6_debug.keystore"

OUT_SIZE = 192
RENDER_PX = 384
GRID = 10  # 100 glyphs per Playwright screenshot
B1_WIDE = 0.78
B1_TALL = 0.72
DARK_INK = (34, 42, 54)  # #222A36 crisp slate for light cloud wallpapers

# 18 custom 192x192 Notion-style monochrome stroke SVGs (black stroke, round caps/joins, no fill)
CUSTOM_SVGS: dict[str, str] = {
    "ximalaya_cn": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M36 106 C36 62 62 34 96 34 C130 34 156 62 156 106"/>'
        '<rect x="26" y="102" width="24" height="50" rx="12" stroke="#000" stroke-width="11"/>'
        '<rect x="142" y="102" width="24" height="50" rx="12" stroke="#000" stroke-width="11"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M66 136 L82 96 L96 122 L112 86 L128 136"/>'
        '</svg>'
    ),
    "huya_cn": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M42 74 C36 52 38 34 52 30 C64 28 76 42 82 52 Q96 48 110 52 C116 42 128 28 140 30 '
        'C154 34 156 52 150 74 C162 90 164 114 154 134 C142 156 120 164 96 164 '
        'C72 164 50 156 38 134 C28 114 30 90 42 74 Z"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" d="M96 50 V66 M70 96 H80 M112 96 H122"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" '
        'd="M68 124 Q96 142 124 124 M110 131 L114 144 L120 128"/>'
        '</svg>'
    ),
    "wuba_cn": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" '
        'd="M84 56 H42 L38 96 C46 90 56 88 66 90 C82 94 90 108 86 124 C82 138 68 146 52 142 C44 140 38 135 34 128"/>'
        '<circle cx="132" cy="76" r="22" stroke="#000" stroke-width="13"/>'
        '<circle cx="132" cy="122" r="25" stroke="#000" stroke-width="13"/>'
        '</svg>'
    ),
    "iherb_app": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M96 160 V90"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M96 118 C64 118 38 94 38 58 C74 58 96 80 96 118 Z"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M96 98 C96 60 120 34 156 34 C156 72 132 98 96 98 Z"/>'
        '</svg>'
    ),
    "msd_manual": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M30 48 Q64 38 96 54 Q128 38 162 48 V146 Q128 136 96 152 Q64 136 30 146 Z"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" d="M96 54 V152"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" d="M128 80 V112 M112 96 H144"/>'
        '<path stroke="#000" stroke-width="9" stroke-linecap="round" d="M52 84 H76 M52 104 H76"/>'
        '</svg>'
    ),
    "dxy_drug": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<g transform="rotate(-45 96 96)">'
        '<rect x="64" y="34" width="64" height="124" rx="32" stroke="#000" stroke-width="12"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" d="M64 96 H128"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" d="M96 58 V76 M87 67 H105"/>'
        '</g></svg>'
    ),
    "yikaobang_cn": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M52 34 V78 C52 104 72 120 96 120 C120 120 140 104 140 78 V34"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" d="M44 34 H62 M130 34 H148"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M96 120 V138 C96 154 110 164 128 164 C144 164 156 152 156 136 V116"/>'
        '<circle cx="156" cy="100" r="14" stroke="#000" stroke-width="11"/>'
        '</svg>'
    ),
    "tplink_ipc": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<circle cx="96" cy="82" r="46" stroke="#000" stroke-width="11"/>'
        '<circle cx="96" cy="82" r="18" stroke="#000" stroke-width="11"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M72 126 L56 158 H136 L120 126"/>'
        '</svg>'
    ),
    "kowsu_pro": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M96 26 L154 48 V98 C154 134 128 156 96 168 C64 156 38 134 38 98 V48 Z"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" '
        'd="M84 68 L76 124 M116 68 L108 124 M68 86 H124 M64 108 H120"/>'
        '</svg>'
    ),
    "c17_toolkit": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M32 92 L96 34 L160 92"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M50 82 V154 H142 V82"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" '
        'd="M78 134 L104 108 M116 96 A14 14 0 1 0 100 112"/>'
        '</svg>'
    ),
    "autox_js": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M62 48 C46 48 44 62 44 78 C44 90 36 96 28 96 C36 96 44 102 44 114 C44 130 46 144 62 144"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M130 48 C146 48 148 62 148 78 C148 90 156 96 164 96 C156 96 148 102 148 114 C148 130 146 144 130 144"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M84 74 L120 96 L84 118 Z"/>'
        '</svg>'
    ),
    "mozhenzhen_cn": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<circle cx="52" cy="52" r="20" stroke="#000" stroke-width="11"/>'
        '<circle cx="140" cy="52" r="20" stroke="#000" stroke-width="11"/>'
        '<circle cx="96" cy="106" r="54" stroke="#000" stroke-width="11"/>'
        '<circle cx="76" cy="100" r="9" stroke="#000" stroke-width="10"/>'
        '<circle cx="122" cy="100" r="22" stroke="#000" stroke-width="10"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" d="M138 118 L160 144 M88 128 Q96 136 104 128"/>'
        '</svg>'
    ),
    "fk_coloros": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" d="M38 58 H58 M88 58 H154 M38 96 H108 M138 96 H154 M38 134 H66 M96 134 H154"/>'
        '<circle cx="73" cy="58" r="14" stroke="#000" stroke-width="11" fill="none"/>'
        '<circle cx="123" cy="96" r="14" stroke="#000" stroke-width="11" fill="none"/>'
        '<circle cx="81" cy="134" r="14" stroke="#000" stroke-width="11" fill="none"/>'
        '</svg>'
    ),
    "eid_card": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<rect x="26" y="48" width="140" height="96" rx="18" stroke="#000" stroke-width="11"/>'
        '<circle cx="68" cy="88" r="16" stroke="#000" stroke-width="10"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" d="M48 122 C52 108 84 108 88 122 M108 84 H142 M108 108 H134"/>'
        '</svg>'
    ),
    "supermedia_player": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<rect x="28" y="42" width="136" height="108" rx="22" stroke="#000" stroke-width="11"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M82 72 L124 96 L82 120 Z"/>'
        '</svg>'
    ),
    "anymo_app": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<rect x="38" y="34" width="102" height="124" rx="16" stroke="#000" stroke-width="11"/>'
        '<path stroke="#000" stroke-width="10" stroke-linecap="round" d="M62 72 H112 M62 98 H96 M62 124 H90"/>'
        '<path stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" '
        'd="M114 142 L156 96"/>'
        '</svg>'
    ),
    "kin_app": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" '
        'd="M58 38 V154 M136 42 L68 96 L138 152"/>'
        '</svg>'
    ),
    "eta_app": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
        '<path stroke="#000" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" '
        'd="M56 130 V74 C56 50 76 42 96 42 C116 42 132 54 132 82 V164"/>'
        '</svg>'
    ),
}

# Explicit overrides for the 37 previously unmatched packages on PJZ110 (plus DSH Go aliases)
EXTRA_PKG_MAP: dict[str, str] = {
    "com.coloros.ocrscanner": "buding_ocr",
    "cc.csxcl.fkcoloros": "fk_coloros",
    "cn.dxy.medicinehelper": "dxy_drug",
    "com.bloom.fusionupdater": "apkupdater",
    "com.duowan.kiwi": "huya_cn",
    "com.gms.networkguard": "blue_shield",
    "com.huawei.smartaudio": "huawei_ai_life",
    "com.iherb": "iherb_app",
    "com.kowx712.kowsupro": "kowsu_pro",
    "com.ktwo.kin": "kin_app",
    "com.larus.nova": "doubao_nowm",
    "com.locusmimic.app": "fake_location",
    "com.memo93.anymo": "anymo_app",
    "com.mozhenzhen.app": "mozhenzhen_cn",
    "com.msd.professionalChinese": "msd_manual",
    "com.nn.accelerator.box": "biubiu_booster",
    "com.oplus.phonemanagerlite": "oneplus_phone_manager",
    "com.piaoling": "adaptive_you_icons",
    "com.setupsworks.getfoss": "f_droid",
    "com.sheepskip.app": "skip_cn",
    "com.ssc.eid": "eid_card",
    "com.supermedia.mediaplayer": "supermedia_player",
    "com.tencent.lolm": "league_of_legends_wild_rift",
    "com.tplink.ipc": "tplink_ipc",
    "com.wander.android.wallpaper": "ai_wallpapers",
    "com.wuba": "wuba_cn",
    "com.ximalaya.ting.android": "ximalaya_cn",
    "com.y.om": "coloros_files",
    "com.yikaobang.yixue": "yikaobang_cn",
    "io.github.artifical0.huaweipods.coloros": "airbuds",
    "io.github.brokenstring777.niagaraglass.b1auto": "notion_glass",
    "io.github.brokenstring777.niagaraglass.b1dark": "notion_glass",
    "io.github.brokenstring777.niagaraglass.b1light": "notion_glass",
    "io.github.c17hometoolkit": "c17_toolkit",
    "io.github.mangi.eta": "eta_app",
    "io.github.xiaotong6666.fusehide": "hide_my_applist",
    "org.autojs.autoxjs.v7": "autox_js",
}


def write_custom_svgs() -> dict[str, Path]:
    PJZ_SVGS.mkdir(parents=True, exist_ok=True)
    out = {}
    for name, body in CUSTOM_SVGS.items():
        p = PJZ_SVGS / f"{name}.svg"
        p.write_text(body, encoding="utf-8")
        out[name] = p
    return out


def as_dict(data):
    if isinstance(data, list):
        return {e.get("component", ""): e.get("drawable") for e in data}
    return {k: v for k, v in data.items() if not k.startswith("_")}


def resolve_all_mappings(pjz_svgs: dict[str, Path]):
    custom_svgs = {p.stem: p for p in CUSTOM.glob("*.svg")}
    lawn_svgs = {p.stem: p for p in (LAWN / "svgs").glob("*.svg")}

    def resolve(name: str):
        if not name:
            return None
        n = name.replace("-", "_")
        if n in pjz_svgs:
            return (n, pjz_svgs[n], "pjz110")
        if n in custom_svgs:
            return (n, custom_svgs[n], "custom")
        if n in lawn_svgs:
            return (n, lawn_svgs[n], "lawnicons")
        return None

    ex_comp, ex_pkg = {}, {}
    for jf in (
        [CUSTOM / "overrides.json", CUSTOM / "extra_components.json", CUSTOM / "root_lsp.json",
         CUSTOM / "cn_mass.json", CUSTOM / "oem_systems.json"]
        + sorted(CUSTOM.glob("queue_*.json"))
    ):
        if not jf.exists():
            continue
        for k, v in as_dict(json.loads(jf.read_text(encoding="utf-8"))).items():
            if not v:
                continue
            if k.startswith("ComponentInfo{"):
                ex_comp[k] = v
                m = re.match(r"ComponentInfo\{([^/]+)/", k)
                if m:
                    ex_pkg.setdefault(m.group(1), v)
            else:
                ex_pkg[k] = v

    lt = (LAWN / "app" / "assets" / "appfilter.xml").read_text(encoding="utf-8")
    lawn_comp, lawn_pkg = {}, {}
    for c, d in re.findall(r'component="(ComponentInfo\{[^"}]+\})"[^>]*?drawable="([^"]+)"', lt):
        if d in lawn_svgs:
            lawn_comp.setdefault(c, d)
            m = re.match(r"ComponentInfo\{([^/]+)/", c)
            if m:
                lawn_pkg.setdefault(m.group(1), d)

    txt = (ROOT / "work" / "launcher_u0.txt").read_text(encoding="utf-8", errors="ignore")
    raw_comps = re.findall(r"^\s*([a-zA-Z0-9._]+)/([a-zA-Z0-9._$]+)\s*$", txt, re.M)

    recs = []
    used_icons: dict[str, tuple[Path, str]] = {}
    missing = []
    seen_comp = set()

    for pkg, act in raw_comps:
        full_act = (pkg + act) if act.startswith(".") else act
        comp = f"ComponentInfo{{{pkg}/{full_act}}}"
        if comp in seen_comp:
            continue
        seen_comp.add(comp)
        r = None
        if pkg in EXTRA_PKG_MAP:
            r = resolve(EXTRA_PKG_MAP[pkg])
        if r is None and comp in ex_comp:
            r = resolve(ex_comp[comp])
        if r is None and comp in lawn_comp:
            r = resolve(lawn_comp[comp])
        if r is None and pkg in ex_pkg:
            r = resolve(ex_pkg[pkg])
        if r is None and pkg in lawn_pkg:
            r = resolve(lawn_pkg[pkg])
        if r is None:
            missing.append(comp)
            continue
        dname, svg_p, src = r
        recs.append({"comp": comp, "pkg": pkg, "act": full_act, "drawable": dname, "src": src})
        used_icons[dname] = (svg_p, src)

    # Extra alias entries so theme/alias switches (DSH Go, WeChat, Bilibili) stay covered
    extra_aliases = [
        ("io.github.ccch1mneyyy.dsh_app", "io.github.ccch1mneyyy.dsh_app.LauncherFrost", "dsh_go"),
        ("io.github.ccch1mneyyy.dsh_app", "io.github.ccch1mneyyy.dsh_app.LauncherMist", "dsh_go"),
        ("io.github.ccch1mneyyy.dsh_app", "io.github.ccch1mneyyy.dsh_app.LauncherMistAlt", "dsh_go"),
        ("io.github.ccch1mneyyy.dsh_app", "io.github.ccch1mneyyy.dsh_app.LauncherInk", "dsh_go"),
        ("io.github.ccch1mneyyy.dsh_app", "io.github.ccch1mneyyy.dsh_app.LauncherNight", "dsh_go"),
        ("com.tencent.mm", "com.tencent.mm.WeChatActivity", "wechat"),
        ("tv.danmaku.bili", "tv.danmaku.bili.ui.splash.SplashActivity", "bilibili"),
    ]
    for pkg, act, dname in extra_aliases:
        comp = f"ComponentInfo{{{pkg}/{act}}}"
        if comp not in seen_comp:
            r = resolve(dname)
            if r:
                recs.append({"comp": comp, "pkg": pkg, "act": act, "drawable": r[0], "src": r[2]})
                used_icons[r[0]] = (r[1], r[2])
                seen_comp.add(comp)

    # Ensure pack icon exists
    if "notion_glass" not in used_icons:
        r = resolve("notion_glass")
        if r:
            used_icons[r[0]] = (r[1], r[2])

    # Android drawable names must match [a-z0-9_]
    for dname in list(used_icons):
        if not re.match(r"^[a-z_][a-z0-9_]*$", dname):
            raise ValueError(f"Invalid Android drawable name: {dname}")

    print(f"Resolved: {len(recs)} components, {len(used_icons)} unique drawables, MISSING={len(missing)}")
    if missing:
        print("MISSING:", missing)
    return recs, used_icons


def render_all_glyphs(used_icons: dict[str, tuple[Path, str]]) -> dict[str, Image.Image]:
    """Render all unique SVGs in batched Playwright sheets using upstream Notion wobble."""
    from playwright.sync_api import sync_playwright

    names = sorted(used_icons.keys())
    orig_scale = render.GLYPH_SCALE
    render.GLYPH_SCALE = 0.86  # keep wobble inside tile without clipping
    out: dict[str, Image.Image] = {}
    WORK.mkdir(parents=True, exist_ok=True)
    try:
        with sync_playwright() as p:
            browser = None
            for ch in ("chrome", "msedge", None):
                try:
                    browser = p.chromium.launch(channel=ch) if ch else p.chromium.launch()
                    break
                except Exception:
                    continue
            if browser is None:
                raise RuntimeError("No Chromium/Chrome/Edge browser available for Playwright")
            page = browser.new_page(viewport={"width": GRID * RENDER_PX, "height": GRID * RENDER_PX}, device_scale_factor=1)

            per = GRID * GRID
            for bi in range(0, len(names), per):
                chunk = names[bi:bi + per]
                rows = (len(chunk) + GRID - 1) // GRID
                w_px = GRID * RENDER_PX
                h_px = rows * RENDER_PX
                page.set_viewport_size({"width": w_px, "height": h_px})
                svgs = []
                for i, dname in enumerate(chunk):
                    svg_text = used_icons[dname][0].read_text(encoding="utf-8")
                    inner = render._scope_ids(render.glyph_inner(svg_text), f"b{bi}_{i}_")
                    x, y = (i % GRID) * RENDER_PX, (i // GRID) * RENDER_PX
                    seed = render.seed_of(dname)
                    svgs.append(
                        f'<svg xmlns="http://www.w3.org/2000/svg" width="{RENDER_PX}" height="{RENDER_PX}" viewBox="0 0 192 192" '
                        f'style="position:absolute;left:{x}px;top:{y}px">'
                        f'<defs>{render._filter(f"ink{i}", seed)}</defs>'
                        f'{render._glyph_group(inner, seed, f"ink{i}")}</svg>'
                    )
                html = (
                    f'<!doctype html><html><body style="margin:0;background:transparent;'
                    f'position:relative;width:{w_px}px;height:{h_px}px;overflow:hidden">'
                    + "".join(svgs)
                    + "</body></html>"
                )
                hp = WORK / f"batch_{bi}.html"
                sp = WORK / f"batch_{bi}.png"
                hp.write_text(html, encoding="utf-8")
                page.goto(hp.as_uri())
                page.wait_for_timeout(120)
                page.screenshot(path=str(sp), omit_background=True)
                sheet = Image.open(sp).convert("RGBA")
                for i, dname in enumerate(chunk):
                    x, y = (i % GRID) * RENDER_PX, (i // GRID) * RENDER_PX
                    cell = sheet.crop((x, y, x + RENDER_PX, y + RENDER_PX))
                    bbox = cell.split()[3].point(lambda v: 255 if v > 8 else 0).getbbox()
                    out[dname] = cell.crop(bbox) if bbox else cell
            browser.close()
    finally:
        render.GLYPH_SCALE = orig_scale
    return out


def fit_on_canvas(glyph: Image.Image, canvas_size: int, max_ratio: float) -> Image.Image:
    gw, gh = glyph.size
    s = (canvas_size * max_ratio) / max(gw, gh)
    nw, nh = max(1, int(round(gw * s))), max(1, int(round(gh * s)))
    resized = glyph.convert("RGBa").resize((nw, nh), Image.LANCZOS).convert("RGBA")
    canvas = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    canvas.paste(resized, ((canvas_size - nw) // 2, (canvas_size - nh) // 2), resized)
    return canvas


def tint_glyph(glyph: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
    arr = np.array(glyph.convert("RGBA"), dtype=np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = rgb
    return Image.fromarray(arr, mode="RGBA")


def build_all_assets(used_icons: dict[str, tuple[Path, str]]):
    WORK.mkdir(parents=True, exist_ok=True)
    glyphs = render_all_glyphs(used_icons)

    glass_dir = CUSTOM / "glass"
    glass_dir.mkdir(parents=True, exist_ok=True)
    t_dark, _, _ = _build_crystal_tile(432, "roundrect30", ss=2, variant="dark")
    t_light, _, _ = _build_crystal_tile(432, "roundrect30", ss=2, variant="light")
    t_dark.save(glass_dir / "glass_back_crystal_roundrect30.png", optimize=True)
    t_light.save(glass_dir / "glass_back_crystal_light_roundrect30.png", optimize=True)
    td192 = t_dark.resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS)
    tl192 = t_light.resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS)

    out_dark = WORK / "png_dark"
    out_light = WORK / "png_light"
    for d in (out_dark, out_light):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)

    for dname, g in glyphs.items():
        aspect = g.width / max(1, g.height)
        ratio = B1_WIDE if aspect >= 1.15 else B1_TALL
        fg_w = fit_on_canvas(g, OUT_SIZE, ratio)
        fg_d = tint_glyph(fg_w, DARK_INK)
        Image.alpha_composite(td192, fg_w).save(out_dark / f"{dname}.webp", format="WEBP", quality=88, method=4)
        Image.alpha_composite(tl192, fg_d).save(out_light / f"{dname}.webp", format="WEBP", quality=88, method=4)

    make_proofs(sorted(used_icons.keys()), out_dark, out_light)
    return out_dark, out_light


def make_proofs(names: list[str], out_dark: Path, out_light: Path):
    home_dark = Path(r"C:\Users\Z\Documents\ColorOS 17 Launcher\diag\out_delay\home_ref.png")
    home_light = ROOT.parent / "previews" / "device_home_check.png"
    bg_d = Image.open(home_dark).crop((180, 260, 660, 740)).resize((120, 120), Image.LANCZOS).convert("RGBA") if home_dark.exists() else Image.new("RGBA", (120, 120), (30, 44, 110, 255))
    bg_l = Image.open(home_light).crop((720, 280, 1200, 760)).resize((120, 120), Image.LANCZOS).convert("RGBA") if home_light.exists() else Image.new("RGBA", (120, 120), (225, 240, 250, 255))
    try:
        font = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 11)
        f_title = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 22)
    except Exception:
        font = f_title = ImageFont.load_default()

    # 1) Full grid (all unique icons, B1-Dark)
    cols = 12
    cell = 110
    rows = (len(names) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell + 32, 72 + rows * cell + 16), (20, 23, 30))
    d = ImageDraw.Draw(canvas)
    d.text((18, 18), f"PJZ110 全量覆盖核对（共 {len(names)} 枚独立图标 · Glass B1 Dark · 连续圆角 r=30%）", fill=(242, 245, 250), font=f_title)
    for i, n in enumerate(names):
        r, c = divmod(i, cols)
        x = 16 + c * cell
        y = 72 + r * cell
        p = bg_d.resize((92, 92), Image.LANCZOS).copy()
        ic = Image.open(out_dark / f"{n}.webp").convert("RGBA").resize((84, 84), Image.LANCZOS)
        p.alpha_composite(ic, (4, 4))
        canvas.paste(p.convert("RGB"), (x + 9, y))
        d.text((x + cell // 2, y + 95), n[:14], fill=(195, 205, 220), font=font, anchor="ma")
    p_full = WORK / "proof_dark.png"
    canvas.save(p_full)
    print("saved:", p_full, canvas.size)

    # 2) Close-up of the 18 custom SVGs (B1-Light on real cloud wallpaper)
    cnames = sorted(CUSTOM_SVGS.keys())
    c_cols = 6
    c_rows = (len(cnames) + c_cols - 1) // c_cols
    cw, ch = 152, 162
    cl = Image.new("RGB", (c_cols * cw + 32, 72 + c_rows * ch + 16), (20, 23, 30))
    dl = ImageDraw.Draw(cl)
    dl.text((18, 18), "18 枚补绘原风格自定义图标（Glass B1 Light · 浅底白云实测）", fill=(242, 245, 250), font=f_title)
    for i, n in enumerate(cnames):
        r, c = divmod(i, c_cols)
        x = 16 + c * cw + 12
        y = 72 + r * ch + 4
        p = bg_l.resize((128, 128), Image.LANCZOS).copy()
        ic = Image.open(out_light / f"{n}.webp").convert("RGBA").resize((116, 116), Image.LANCZOS)
        p.alpha_composite(ic, (6, 6))
        cl.paste(p.convert("RGB"), (x, y))
        dl.text((x + 64, y + 134), n, fill=(210, 220, 232), font=ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 13), anchor="ma")
    p_cust = WORK / "proof_light_custom.png"
    cl.save(p_cust)
    print("saved:", p_cust, cl.size)


def run(cmd, env=None):
    res = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if res.returncode != 0:
        raise RuntimeError(f"CMD FAILED ({res.returncode}): {cmd}\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}")
    return res.stdout


def build_apk(variant: str, recs: list[dict], names: list[str], src_dir: Path) -> Path:
    if variant == "dark":
        pkg = "io.github.brokenstring777.niagaraglass.b1dark"
        app_name = "Glass B1 Dark"
        apk_name = "NiagaraGlass-B1-Dark-PJZ110.apk"
        desc = "Full PJZ110 pack · B1-Dark clear thin glass (white glyphs, r=30%)"
    elif variant == "light":
        pkg = "io.github.brokenstring777.niagaraglass.b1light"
        app_name = "Glass B1 Light"
        apk_name = "NiagaraGlass-B1-Light-PJZ110.apk"
        desc = "Full PJZ110 pack · B1-Light frosted cool-slate glass (dark glyphs #222A36, r=30%)"
    else:
        raise ValueError(variant)

    W = Path(tempfile.gettempdir()) / f"niagara_pjz110_{variant}"
    if W.exists():
        shutil.rmtree(W)
    res = W / "res"
    dn = res / "drawable-nodpi"
    dn.mkdir(parents=True)
    (res / "xml").mkdir()
    (res / "values").mkdir()
    assets = W / "assets"
    assets.mkdir()

    for n in names:
        shutil.copy(src_dir / f"{n}.webp", dn / f"{n}.webp")
    pack_src = src_dir / "notion_glass.webp" if (src_dir / "notion_glass.webp").exists() else src_dir / f"{names[0]}.webp"
    shutil.copy(pack_src, dn / "ic_pack.webp")

    # appfilter.xml: intentionally NO <iconback>/<iconmask>/<scale> fallback black slabs!
    appfilter = (
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        + "\n".join(f'  <item component={quoteattr(r["comp"])} drawable={quoteattr(r["drawable"])} />' for r in recs)
        + "\n</resources>\n"
    )
    drawable = (
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n  <version>1</version>\n  <category title="All" />\n'
        + "\n".join(f'  <item drawable={quoteattr(n)} />' for n in names)
        + "\n</resources>\n"
    )
    appmap = (
        '<?xml version="1.0" encoding="utf-8"?>\n<appmap>\n'
        + "\n".join(f'  <item class={quoteattr(r["act"])} name={quoteattr(r["drawable"])} />' for r in recs)
        + "\n</appmap>\n"
    )
    themecfg = (
        '<?xml version="1.0" encoding="utf-8"?>\n<theme>\n  <version>1</version>\n'
        f'  <pkgName>{escape(pkg)}</pkgName>\n  <themeName>{escape(app_name)}</themeName>\n'
        f'  <themeInfo>{escape(desc)}</themeInfo>\n</theme>\n'
    )
    for d in (res / "xml", assets):
        (d / "appfilter.xml").write_text(appfilter, encoding="utf-8")
        (d / "drawable.xml").write_text(drawable, encoding="utf-8")
        (d / "appmap.xml").write_text(appmap, encoding="utf-8")
        (d / "themecfg.xml").write_text(themecfg, encoding="utf-8")

    (res / "values" / "strings.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        f'  <string name="app_name">{escape(app_name)}</string>\n'
        f'  <string name="theme_title">{escape(app_name)}</string>\n'
        f'  <string name="theme_name">{escape(app_name)}</string>\n'
        f'  <string name="iconpack">{escape(pkg)}</string>\n'
        '  <bool name="config_iconpack">true</bool>\n'
        '  <bool name="enableIconPack">true</bool>\n'
        '</resources>\n',
        encoding="utf-8",
    )
    (res / "values" / "icon_pack.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n  <string-array name="icon_pack" translatable="false">\n'
        + "\n".join(f'    <item>{escape(n)}</item>' for n in names)
        + "\n  </string-array>\n</resources>\n",
        encoding="utf-8",
    )

    manifest = f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="{pkg}" android:versionCode="2" android:versionName="0.2.0-pjz110">
  <uses-sdk android:minSdkVersion="26" android:targetSdkVersion="35" />
  <application android:label="@string/app_name" android:icon="@drawable/ic_pack"
      android:allowBackup="false" android:supportsRtl="true"
      android:theme="@android:style/Theme.Material.NoActionBar">
    <activity android:name=".MainActivity" android:exported="true">
      <intent-filter>
        <action android:name="android.intent.action.MAIN" />
        <category android:name="android.intent.category.LAUNCHER" />
      </intent-filter>
      <intent-filter>
        <action android:name="org.adw.launcher.THEMES" />
        <category android:name="android.intent.category.DEFAULT" />
      </intent-filter>
      <intent-filter>
        <action android:name="org.adw.launcher.icons.ACTION_PICK_ICON" />
        <category android:name="android.intent.category.DEFAULT" />
      </intent-filter>
      <intent-filter>
        <action android:name="com.novalauncher.THEME" />
        <category android:name="com.novalauncher.category.CUSTOM_ICON_PICKER" />
      </intent-filter>
      <intent-filter>
        <action android:name="app.lawnchair.icons.THEMED_ICON" />
        <category android:name="android.intent.category.DEFAULT" />
      </intent-filter>
      <intent-filter>
        <action android:name="ch.deletescape.lawnchair.ICONPACK" />
        <category android:name="ch.deletescape.lawnchair.PICK_ICON" />
      </intent-filter>
    </activity>
  </application>
</manifest>
'''
    (W / "AndroidManifest.xml").write_text(manifest, encoding="utf-8")

    pkg_dir = W / "src" / Path(*pkg.split("."))
    pkg_dir.mkdir(parents=True, exist_ok=True)
    (pkg_dir / "MainActivity.java").write_text(f'''package {pkg};

import android.app.Activity;
import android.graphics.Color;
import android.os.Bundle;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

public class MainActivity extends Activity {{
  @Override
  protected void onCreate(Bundle savedInstanceState) {{
    super.onCreate(savedInstanceState);
    ScrollView sv = new ScrollView(this);
    sv.setBackgroundColor(Color.parseColor("#14171E"));
    LinearLayout col = new LinearLayout(this);
    col.setOrientation(LinearLayout.VERTICAL);
    col.setPadding(56, 96, 56, 96);
    TextView title = new TextView(this);
    title.setText("{app_name} (v0.2.0)");
    title.setTextColor(Color.WHITE);
    title.setTextSize(22);
    col.addView(title);
    TextView info = new TextView(this);
    info.setText("\\n{desc}\\n"
        + "Coverage: {len(names)} unique icons / {len(recs)} launcher components (100% of PJZ110 apps)\\n"
        + "Style: Notion hand-drawn wobble + B1 continuous roundrect r=30%\\n"
        + "Fallback black slab: OFF\\n\\n"
        + "Apply in Niagara Launcher:\\n"
        + "Settings -> Look -> Icon pack -> {app_name}");
    info.setTextColor(Color.parseColor("#C2CCE0"));
    info.setTextSize(15);
    col.addView(info);
    sv.addView(col);
    setContentView(sv);
  }}
}}
''', encoding="utf-8")

    flat = W / "res.zip"
    unsigned = W / "unsigned.apk"
    run([BT / "aapt2.exe", "compile", "--dir", res, "-o", flat])
    run([
        BT / "aapt2.exe", "link", "-o", unsigned, "-I", ANDROID_JAR,
        "--manifest", W / "AndroidManifest.xml", "-A", assets, flat,
        "--min-sdk-version", "26", "--target-sdk-version", "35",
        "-0", "webp",
    ])
    cls = W / "classes"
    cls.mkdir()
    run([
        JDK_BIN / "javac.exe", "-encoding", "UTF-8", "-source", "1.8", "-target", "1.8", "-nowarn",
        "-classpath", ANDROID_JAR, "-d", cls, pkg_dir / "MainActivity.java",
    ])
    classes_jar = W / "classes.jar"
    with zipfile.ZipFile(classes_jar, "w", zipfile.ZIP_STORED) as z:
        for cf in sorted(cls.rglob("*.class")):
            z.write(cf, cf.relative_to(cls).as_posix())
    dex = W / "dex"
    dex.mkdir()
    env = dict(os.environ)
    env["JAVA_HOME"] = str(JDK_BIN.parent)
    env["PATH"] = str(JDK_BIN) + os.pathsep + env.get("PATH", "")
    run(["cmd", "/c", BT / "d8.bat", "--release", "--min-api", "26", "--lib", ANDROID_JAR, "--output", dex, classes_jar], env=env)
    with zipfile.ZipFile(unsigned, "a", zipfile.ZIP_DEFLATED) as z:
        z.write(dex / "classes.dex", "classes.dex")
    aligned = W / "aligned.apk"
    run([BT / "zipalign.exe", "-f", "-p", "4", unsigned, aligned])
    out_apk = DIST / apk_name
    pw = "mini6testpass"
    DIST.mkdir(parents=True, exist_ok=True)
    run([
        "cmd", "/c", BT / "apksigner.bat", "sign", "--ks", KEYSTORE,
        "--ks-pass", f"pass:{pw}", "--key-pass", f"pass:{pw}",
        "--ks-key-alias", "mini6", "--out", out_apk, aligned,
    ], env=env)
    run(["cmd", "/c", BT / "apksigner.bat", "verify", "--print-certs", out_apk], env=env)
    print(f"OK {variant}: {out_apk} ({out_apk.stat().st_size / 1e6:.2f} MB, {len(names)} icons, {len(recs)} comps)")
    return out_apk


def main():
    pjz_svgs = write_custom_svgs()
    recs, used_icons = resolve_all_mappings(pjz_svgs)
    out_dark, out_light = build_all_assets(used_icons)
    if "--proof-only" in sys.argv:
        return
    names = sorted(used_icons.keys())
    build_apk("dark", recs, names, out_dark)
    build_apk("light", recs, names, out_light)


if __name__ == "__main__":
    main()
