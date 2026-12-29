"""Build minimal 6-icon Niagara test APKs using Notion wobble + B1 crystal roundrect30 tile.

Reuses upstream render.py SVG hand-drawn wobble filter (feTurbulence + feDisplacementMap + rotation)
and make_glass.py B1 clear thin liquid-glass tile (continuous rounded corners r=30%).

No <iconback>/<iconmask>/<scale> fallback tags are written into appfilter.xml so unmapped apps keep
their original icons on Niagara Launcher.

Outputs:
  work/mini6/proof_v2_all3.png                  Visual proof of B1-Dark / B1-Light / B1-Auto on light & dark walls
  dist/NiagaraGlass-B1-Dark-6.apk               Clear white-glyph B1 for dark wallpapers (also bundles alternates)
  dist/NiagaraGlass-B1-Light-6.apk              Frosted dark-glyph B1 for bright wallpapers (also bundles alternates)
  dist/NiagaraGlass-B1-Auto-6.apk               Light smoked-slate white-glyph B1 for both dark & light wallpapers
"""
from __future__ import annotations

import os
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
WORK = ROOT / "work" / "mini6"
SVG_DIR = WORK / "svgs"
DIST = ROOT / "dist"
CUSTOM = ROOT / "custom"

sys.path.insert(0, str(TOOLS))
import render  # noqa: E402
from make_glass import _build_crystal_tile  # noqa: E402

# Default host toolchain locations (overridable via env vars)
ANDROID_SDK = Path(os.environ.get("ANDROID_HOME", r"C:\Users\Z\AppData\Local\Android\Sdk"))
BT = ANDROID_SDK / "build-tools" / "35.0.0"
ANDROID_JAR = ANDROID_SDK / "platforms" / "android-35" / "android.jar"
JDK_BIN = Path(os.environ.get("JAVA_HOME", r"C:\Users\Z\AppData\Local\Java\jdk-17")) / "bin"
KEYSTORE = ROOT / ".sdk" / "mini6_debug.keystore"

OUT_SIZE = 192
RENDER_PX = 512
# Target longest ink edge inside the 192px tile: optical margin tuning
# Wide glyphs (e.g. WeChat) fill ~0.78 (~92/118px); square/tall glyphs sit at ~0.72 to clear the rim cleanly
B1_GLYPH_MAX_RATIO_WIDE = 0.78
B1_GLYPH_MAX_RATIO_TALL = 0.72
A_GLYPH_MAX_RATIO = 0.84

# 6 representative glyphs, 7 desktop positions (WeChat clone shares WeChat's component/drawable)
ICONS = [
    ("wechat", SVG_DIR / "wechat.svg", "WeChat", [
        "com.tencent.mm/com.tencent.mm.ui.LauncherUI",
        "com.tencent.mm/com.tencent.mm.WeChatActivity",
    ]),
    ("qq", SVG_DIR / "qq.svg", "QQ", [
        "com.tencent.mobileqq/com.tencent.mobileqq.activity.SplashActivity",
    ]),
    ("quetta", SVG_DIR / "quetta.svg", "Quetta", [
        "net.quetta.browser/com.google.android.apps.chrome.Main",
    ]),
    ("dsh_go", CUSTOM / "dsh_go.svg", "DSH Go", [
        "io.github.ccch1mneyyy.dsh_app/io.github.ccch1mneyyy.dsh_app.LauncherFrost",
        "io.github.ccch1mneyyy.dsh_app/io.github.ccch1mneyyy.dsh_app.LauncherMist",
        "io.github.ccch1mneyyy.dsh_app/io.github.ccch1mneyyy.dsh_app.LauncherMistAlt",
        "io.github.ccch1mneyyy.dsh_app/io.github.ccch1mneyyy.dsh_app.LauncherInk",
        "io.github.ccch1mneyyy.dsh_app/io.github.ccch1mneyyy.dsh_app.LauncherNight",
    ]),
    ("bilibili", SVG_DIR / "bilibili.svg", "Bilibili", [
        "tv.danmaku.bili/tv.danmaku.bili.ui.splash.SplashActivity",
        "tv.danmaku.bili/tv.danmaku.bili.MainActivityV2",
    ]),
    ("flclash", SVG_DIR / "flclash.svg", "FlClash", [
        "com.follow.clash/com.follow.clash.MainActivity",
    ]),
]


def render_wobble_glyphs(tile_px: int = RENDER_PX) -> dict[str, Image.Image]:
    """Render all 6 SVGs with exact upstream Notion hand-drawn wobble via Playwright."""
    from playwright.sync_api import sync_playwright

    # Render glyphs at scale=1.0 inside the SVG viewBox first, then normalize by real ink bbox
    # so Lawnicons / custom SVGs with different internal padding hit consistent visual weight!
    orig_scale = render.GLYPH_SCALE
    render.GLYPH_SCALE = 0.88  # keep wobble inside canvas without clipping
    try:
        cols = 3
        rows = 2
        w_px = cols * tile_px
        h_px = rows * tile_px
        svgs = []
        for i, (name, path, _, _) in enumerate(ICONS):
            svg_text = path.read_text(encoding="utf-8")
            inner = render._scope_ids(render.glyph_inner(svg_text), f"m{i}_")
            x, y = (i % cols) * tile_px, (i // cols) * tile_px
            seed = render.seed_of(name)
            svgs.append(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{tile_px}" height="{tile_px}" viewBox="0 0 192 192" '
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
        html_path = WORK / "glyphs.html"
        html_path.write_text(html, encoding="utf-8")
        sheet_path = WORK / "glyphs_sheet.png"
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
            page = browser.new_page(viewport={"width": w_px, "height": h_px}, device_scale_factor=1)
            page.goto(html_path.as_uri())
            page.wait_for_timeout(150)
            page.screenshot(path=str(sheet_path), omit_background=True)
            browser.close()
    finally:
        render.GLYPH_SCALE = orig_scale

    sheet = Image.open(sheet_path).convert("RGBA")
    out: dict[str, Image.Image] = {}
    for i, (name, _, _, _) in enumerate(ICONS):
        x, y = (i % 3) * tile_px, (i // 3) * tile_px
        cell = sheet.crop((x, y, x + tile_px, y + tile_px))
        # Trim empty transparent margin so we can scale accurately to target ratio
        alpha = cell.split()[3]
        bbox = alpha.point(lambda v: 255 if v > 8 else 0).getbbox()
        out[name] = cell.crop(bbox) if bbox else cell
    return out


def fit_on_canvas(glyph: Image.Image, canvas_size: int, max_ratio: float) -> Image.Image:
    gw, gh = glyph.size
    target = canvas_size * max_ratio
    s = target / max(gw, gh)
    nw, nh = max(1, int(round(gw * s))), max(1, int(round(gh * s)))
    resized = glyph.convert("RGBa").resize((nw, nh), Image.LANCZOS).convert("RGBA")
    canvas = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    canvas.paste(resized, ((canvas_size - nw) // 2, (canvas_size - nh) // 2), resized)
    return canvas


def tint_glyph(glyph: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
    """Recolor anti-aliased glyph preserving exact alpha matte."""
    arr = np.array(glyph.convert("RGBA"), dtype=np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = rgb
    return Image.fromarray(arr, mode="RGBA")


def build_assets():
    WORK.mkdir(parents=True, exist_ok=True)
    raw_glyphs = render_wobble_glyphs(RENDER_PX)

    # Generate all 3 B1 continuous roundrect30 tiles (432 -> 192)
    glass_dir = ROOT / "custom" / "glass"
    glass_dir.mkdir(parents=True, exist_ok=True)
    tiles_192 = {}
    for var, fname in [
        ("dark", "glass_back_crystal_roundrect30.png"),
        ("light", "glass_back_crystal_light_roundrect30.png"),
        ("universal", "glass_back_crystal_auto_roundrect30.png"),
    ]:
        t_hi, _, _ = _build_crystal_tile(432, "roundrect30", ss=2, variant=var)
        t_hi.save(glass_dir / fname, optimize=True)
        tiles_192[var] = t_hi.resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS)

    dirs = {
        "dark": WORK / "out_b1_dark",
        "light": WORK / "out_b1_light",
        "auto": WORK / "out_b1_auto",
        "a": WORK / "out_a",
    }
    for d in dirs.values():
        d.mkdir(parents=True, exist_ok=True)

    DARK_INK = (34, 42, 54)  # #222A36 crisp slate for light cloud wallpapers
    for name, _, _, _ in ICONS:
        g = raw_glyphs[name]
        # Scheme A: transparent white contour
        ga = fit_on_canvas(g, OUT_SIZE, A_GLYPH_MAX_RATIO)
        ga.save(dirs["a"] / f"{name}.png")
        # Optical sizing ratio (kept unchanged per real-device confirmation: 139x139px slot looks ideal)
        aspect = g.width / max(1, g.height)
        ratio = B1_GLYPH_MAX_RATIO_WIDE if aspect >= 1.15 else B1_GLYPH_MAX_RATIO_TALL
        fg_white = fit_on_canvas(g, OUT_SIZE, ratio)
        fg_dark = tint_glyph(fg_white, DARK_INK)

        Image.alpha_composite(tiles_192["dark"], fg_white).save(dirs["dark"] / f"{name}.png")
        Image.alpha_composite(tiles_192["light"], fg_dark).save(dirs["light"] / f"{name}.png")
        Image.alpha_composite(tiles_192["universal"], fg_white).save(dirs["auto"] / f"{name}.png")

    make_v2_proof(dirs)
    return dirs


def make_v2_proof(dirs: dict[str, Path]):
    home_dark = Path(r"C:\Users\Z\Documents\ColorOS 17 Launcher\diag\out_delay\home_ref.png")
    home_light = ROOT.parent / "previews" / "device_home_check.png"
    bg_dark = Image.open(home_dark).crop((180, 260, 660, 740)).resize((220, 220), Image.LANCZOS).convert("RGBA") if home_dark.exists() else Image.new("RGBA", (220, 220), (36, 52, 128, 255))
    bg_mixed = Image.open(home_dark).crop((610, 1520, 1080, 1990)).resize((220, 220), Image.LANCZOS).convert("RGBA") if home_dark.exists() else Image.new("RGBA", (220, 220), (140, 120, 90, 255))
    bg_cloud = Image.open(home_light).crop((720, 280, 1200, 760)).resize((220, 220), Image.LANCZOS).convert("RGBA") if home_light.exists() else Image.new("RGBA", (220, 220), (225, 240, 250, 255))
    try:
        f_lbl = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 16)
        f_row = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 18)
        f_title = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 24)
    except Exception:
        f_lbl = f_row = f_title = ImageFont.load_default()

    rows = [
        ("B1-Dark（深壁纸 · 白线）", "dark", bg_dark),
        ("B1-Light（浅壁纸 · 深灰线）", "light", bg_cloud),
        ("B1-Auto（通用微熏 · 浅云实测）", "auto", bg_cloud),
        ("B1-Auto（通用微熏 · 深星实测）", "auto", bg_dark),
        ("B1-Auto（通用微熏 · 明暗交界）", "auto", bg_mixed),
    ]
    left_w = 278
    cw = 166
    rh = 176
    pad = 24
    W = pad * 2 + left_w + len(ICONS) * cw
    H = 96 + len(rows) * rh + 28
    canvas = Image.new("RGB", (W, H), (20, 23, 30))
    d = ImageDraw.Draw(canvas)
    d.text((pad, 20), "Mini-6 v2 实机三套方案核对（连续圆角 r=30% · 保留 Notion 微手绘抖动）", fill=(242, 245, 250), font=f_title)
    d.text((pad, 56), "直接采用你的两张真实壁纸（白云浅底 & 皮卡丘深蓝星空）检验对比度、玻璃通透感与外沿清晰度。", fill=(162, 174, 192), font=f_lbl)

    for ri, (rtitle, key, bg) in enumerate(rows):
        ry = 96 + ri * rh
        d.text((pad, ry + 78), rtitle, fill=(236, 240, 248), font=f_row, anchor="lm")
        for ci, (name, _, label, _) in enumerate(ICONS):
            x = pad + left_w + ci * cw + (cw - 146) // 2
            patch = bg.resize((146, 146), Image.LANCZOS).copy()
            ic = Image.open(dirs[key] / f"{name}.png").convert("RGBA").resize((132, 132), Image.LANCZOS)
            patch.alpha_composite(ic, (7, 7))
            canvas.paste(patch.convert("RGB"), (x, ry + 4))
            if ri == 0:
                d.text((x + 73, ry + 156), label, fill=(156, 168, 186), font=f_lbl, anchor="ma")

    out_path = WORK / "proof_v2_all3.png"
    canvas.save(out_path)
    print("saved proof:", out_path, canvas.size)


def run(cmd, env=None):
    res = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, env=env)
    if res.returncode != 0:
        raise RuntimeError(f"CMD FAILED ({res.returncode}): {cmd}\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}")
    return res.stdout


def build_apk(variant: str, dirs: dict[str, Path]) -> Path:
    specs = {
        "dark": (
            "io.github.brokenstring777.niagaraglass.b1dark",
            "Glass B1 Dark",
            "NiagaraGlass-B1-Dark-6.apk",
            "B1-Dark clear thin glass (white glyphs for dark wallpapers)",
        ),
        "light": (
            "io.github.brokenstring777.niagaraglass.b1light",
            "Glass B1 Light",
            "NiagaraGlass-B1-Light-6.apk",
            "B1-Light frosted cool-slate glass (dark glyphs #222A36 for bright wallpapers)",
        ),
        "auto": (
            "io.github.brokenstring777.niagaraglass.b1auto",
            "Glass B1 Auto",
            "NiagaraGlass-B1-Auto-6.apk",
            "B1-Auto light smoked-slate glass (alpha=0.28, white glyphs for dark & light wallpapers)",
        ),
    }
    if variant not in specs:
        raise ValueError(variant)
    pkg, app_name, apk_name, desc = specs[variant]
    primary_dir = dirs[variant]
    alt_entries = [(k, dirs[k], f"alt_{k}_") for k in ("dark", "light", "auto", "a") if k != variant]

    W = Path(tempfile.gettempdir()) / f"niagara_mini6_{variant}"
    if W.exists():
        shutil.rmtree(W)
    res = W / "res"
    dn = res / "drawable-nodpi"
    dn.mkdir(parents=True)
    (res / "xml").mkdir()
    (res / "values").mkdir()
    assets = W / "assets"
    assets.mkdir()

    # Copy primary 6 drawables + alternate variants for manual single-icon switching
    all_drawables = []
    alt_names = []
    for name, _, _, _ in ICONS:
        shutil.copy(primary_dir / f"{name}.png", dn / f"{name}.png")
        all_drawables.append(name)
    for _, adir, aprefix in alt_entries:
        for name, _, _, _ in ICONS:
            aname = f"{aprefix}{name}"
            shutil.copy(adir / f"{name}.png", dn / f"{aname}.png")
            all_drawables.append(aname)
            alt_names.append(aname)
    shutil.copy(primary_dir / "wechat.png", dn / "ic_pack.png")

    # appfilter.xml: intentionally NO <iconback>, <iconmask>, or <scale> so unmapped apps stay untouched!
    items = []
    appmap_items = []
    for name, _, _, comps in ICONS:
        for comp in comps:
            items.append(f'  <item component={quoteattr("ComponentInfo{" + comp + "}")} drawable={quoteattr(name)} />')
            act = comp.split("/", 1)[1]
            appmap_items.append(f'  <item class={quoteattr(act)} name={quoteattr(name)} />')

    appfilter = (
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        + "\n".join(items)
        + "\n</resources>\n"
    )
    drawable = (
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n  <version>1</version>\n'
        '  <category title="Primary (6)" />\n'
        + "\n".join(f'  <item drawable={quoteattr(name)} />' for name, _, _, _ in ICONS)
        + '\n  <category title="Alternate Variants" />\n'
        + "\n".join(f'  <item drawable={quoteattr(n)} />' for n in alt_names)
        + "\n</resources>\n"
    )
    appmap = '<?xml version="1.0" encoding="utf-8"?>\n<appmap>\n' + "\n".join(appmap_items) + "\n</appmap>\n"
    themecfg = (
        '<?xml version="1.0" encoding="utf-8"?>\n<theme>\n  <version>1</version>\n'
        f'  <pkgName>{escape(pkg)}</pkgName>\n  <themeName>{escape(app_name)}</themeName>\n'
        '  <themeInfo>Niagara Liquid Glass Mini-6 Test Pack</themeInfo>\n</theme>\n'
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
        + "\n".join(f'    <item>{escape(n)}</item>' for n in all_drawables)
        + "\n  </string-array>\n</resources>\n",
        encoding="utf-8",
    )

    manifest = f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="{pkg}" android:versionCode="1" android:versionName="0.1.0-mini6">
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

    # Minimal clean companion Activity supporting basic status display
    pkg_dir = W / "src" / Path(*pkg.split("."))
    pkg_dir.mkdir(parents=True, exist_ok=True)
    (pkg_dir / "MainActivity.java").write_text(f'''package {pkg};

import android.app.Activity;
import android.graphics.Color;
import android.os.Bundle;
import android.view.Gravity;
import android.widget.ImageView;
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
    title.setText("{app_name}");
    title.setTextColor(Color.WHITE);
    title.setTextSize(22);
    col.addView(title);
    TextView info = new TextView(this);
    info.setText("\\nVariant: {desc}\\n"
        + "Line style: Notion hand-drawn wobble (upstream render.py)\\n"
        + "Fallback tile: OFF (unmapped apps stay untouched)\\n"
        + "Test apps (6): WeChat, QQ, Quetta, DSH Go, Bilibili, FlClash\\n\\n"
        + "In Niagara Launcher:\\n"
        + "Settings -> Look -> Icon pack -> {app_name}");
    info.setTextColor(Color.parseColor("#C2CCE0"));
    info.setTextSize(15);
    col.addView(info);
    LinearLayout grid = new LinearLayout(this);
    grid.setOrientation(LinearLayout.HORIZONTAL);
    grid.setGravity(Gravity.CENTER_VERTICAL);
    grid.setPadding(0, 48, 0, 24);
    int[] ids = new int[] {{
      getResources().getIdentifier("wechat", "drawable", getPackageName()),
      getResources().getIdentifier("qq", "drawable", getPackageName()),
      getResources().getIdentifier("quetta", "drawable", getPackageName()),
      getResources().getIdentifier("dsh_go", "drawable", getPackageName()),
      getResources().getIdentifier("bilibili", "drawable", getPackageName()),
      getResources().getIdentifier("flclash", "drawable", getPackageName())
    }};
    for (int id : ids) {{
      ImageView iv = new ImageView(this);
      iv.setImageResource(id);
      LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(128, 128);
      lp.setMargins(12, 0, 12, 0);
      grid.addView(iv, lp);
    }}
    col.addView(grid);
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
        "-0", "png",
    ])

    cls = W / "classes"
    cls.mkdir()
    java_file = pkg_dir / "MainActivity.java"
    run([
        JDK_BIN / "javac.exe", "-encoding", "UTF-8", "-source", "1.8", "-target", "1.8", "-nowarn",
        "-classpath", ANDROID_JAR, "-d", cls, java_file,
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
    run([
        "cmd", "/c", BT / "d8.bat", "--release", "--min-api", "26",
        "--lib", ANDROID_JAR, "--output", dex, classes_jar,
    ], env=env)
    with zipfile.ZipFile(unsigned, "a", zipfile.ZIP_DEFLATED) as z:
        z.write(dex / "classes.dex", "classes.dex")

    aligned = W / "aligned.apk"
    run([BT / "zipalign.exe", "-f", "-p", "4", unsigned, aligned])

    KEYSTORE.parent.mkdir(parents=True, exist_ok=True)
    pw = "mini6testpass"
    if not KEYSTORE.exists():
        run([
            JDK_BIN / "keytool.exe", "-genkeypair", "-keystore", KEYSTORE,
            "-storepass", pw, "-keypass", pw, "-alias", "mini6",
            "-keyalg", "RSA", "-keysize", "2048", "-validity", "10000",
            "-dname", "CN=NiagaraGlassMini6, O=Personal, C=CN",
        ])
    DIST.mkdir(parents=True, exist_ok=True)
    out_apk = DIST / apk_name
    run([
        "cmd", "/c", BT / "apksigner.bat", "sign", "--ks", KEYSTORE,
        "--ks-pass", f"pass:{pw}", "--key-pass", f"pass:{pw}",
        "--ks-key-alias", "mini6", "--out", out_apk, aligned,
    ], env=env)
    run(["cmd", "/c", BT / "apksigner.bat", "verify", "--print-certs", out_apk], env=env)
    print(f"OK {variant}: {out_apk} ({out_apk.stat().st_size / 1024:.1f} KB)")
    return out_apk


def main():
    dirs = build_assets()
    if "--proof-only" in sys.argv:
        return
    for v in ("dark", "light", "auto"):
        build_apk(v, dirs)


if __name__ == "__main__":
    main()
