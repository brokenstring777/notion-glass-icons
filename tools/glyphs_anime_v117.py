"""High-clarity, abstracted anime & character icons (29 icons, Goldilocks 6.0-7.8px strokes).

Design principles:
- Keep user-approved cute natural-bangs silhouettes (yuanmeng_gfx, bilipai, xiaodou_ai,
  li_tiaotiao_cn, gogh, laqoo) with bold readable stroke weights (6.0-7.8px) for 72px legibility.
- Abstract 1-2 unmistakable signature features per character using simplified, natural vertical /
  sweeping anime hair locks — never literal painting-tracing and never stiff symmetric arches.

Run: python tools/glyphs_anime_v117.py [optional icon names...]
"""
from pathlib import Path
import os
import sys
import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from glyph_prims import P, C, E, D, R, G, T  # noqa: F401

OUT = Path(__file__).resolve().parent.parent / "custom"
ART = Path(os.environ.get("NI_CONCEPT_DIR", "")) if os.environ.get("NI_CONCEPT_DIR") else None


def _contour_to_smooth_path(pts):
    n = len(pts)
    if n < 3:
        return ""
    out = [f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1x = p1[0] + (p2[0] - p0[0]) / 6.0
        c1y = p1[1] + (p2[1] - p0[1]) / 6.0
        c2x = p2[0] - (p3[0] - p1[0]) / 6.0
        c2y = p2[1] - (p3[1] - p1[1]) / 6.0
        out.append(f"C{c1x:.1f} {c1y:.1f} {c2x:.1f} {c2y:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    out.append("Z")
    return " ".join(out)


def _raster_cell_to_svg(pil_img: Image.Image, target_box=166.0, dilate_px=3, eps_ratio=0.0022):
    gray = np.array(pil_img.convert("L"))
    h, w = gray.shape
    m = max(6, int(min(h, w) * 0.035))
    gray = gray[m:h - m, m:w - m]
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    _, bw = cv2.threshold(blur, 185, 255, cv2.THRESH_BINARY_INV)
    num_l, labels, stats, _ = cv2.connectedComponentsWithStats(bw, connectivity=8)
    clean = np.zeros_like(bw)
    min_area = max(12, int((bw.shape[0] * bw.shape[1]) * 0.00012))
    for i in range(1, num_l):
        if stats[i, cv2.CC_STAT_AREA] >= min_area:
            clean[labels == i] = 255
    if dilate_px > 0:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * dilate_px + 1, 2 * dilate_px + 1))
        clean = cv2.dilate(clean, k, iterations=1)
    ys, xs = np.where(clean > 0)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    bw_w, bw_h = x1 - x0 + 1, y1 - y0 + 1
    scale = target_box / max(bw_w, bw_h)
    ox = (192.0 - bw_w * scale) / 2.0 - x0 * scale
    oy = (192.0 - bw_h * scale) / 2.0 - y0 * scale
    contours, _ = cv2.findContours(clean, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    eps = max(0.9, max(bw_w, bw_h) * eps_ratio)
    subpaths = []
    for cnt in contours:
        if cv2.contourArea(cnt) < 12:
            continue
        approx = cv2.approxPolyDP(cnt, eps, True)
        if len(approx) < 3:
            continue
        pts = [(float(p[0][0]) * scale + ox, float(p[0][1]) * scale + oy) for p in approx]
        subpaths.append(_contour_to_smooth_path(pts))
    d = " ".join(subpaths)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192"><path fill="#000" fill-rule="evenodd" d="{d}"/></svg>\n'


def generate_bold_traced_4(only=None):
    """Bold smooth evenodd vector trace for gogh, anich, laqoo, picacg_girl."""
    if ART is None or not (ART / "concept_sheet_a_1797522597789.jpg").exists():
        return 0
    sa = Image.open(ART / "concept_sheet_a_1797522597789.jpg")
    wa, ha = sa.size
    specs = [
        ("gogh", sa.crop((0, 0, wa // 2, ha // 2)), 166.0, 3),
        ("anich", sa.crop((wa // 2, 0, wa, ha // 2)), 166.0, 2),
        ("laqoo", sa.crop((0, ha // 2, wa // 2, ha)), 166.0, 3),
        ("picacg_girl", sa.crop((wa // 2, ha // 2, wa, ha)), 166.0, 2),
    ]
    wrote = 0
    for name, crop, tbox, dil in specs:
        if only and name not in only:
            continue
        svg = _raster_cell_to_svg(crop, target_box=tbox, dilate_px=dil)
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        wrote += 1
    return wrote


# ==============================================================================
# 25 bold, abstracted, natural-anime-hair SVGs (Goldilocks 6.0-7.8px line weight)
# ==============================================================================
I = {
    # 1. 鸢梦画质助手 (yuanmeng_gfx) — KEEP user-praised v1.1.7 design, slightly boldened & decluttered for 72px!
    "yuanmeng_gfx": [
        # Perky fox/cat ears + ahoge curl + hair crown
        P("M32 82 C24 60 24 34 30 22 C44 26 62 36 74 48", 7.4),
        P("M160 82 C168 60 168 34 162 22 C148 26 130 36 118 48", 7.4),
        P("M80 44 C72 24 94 12 116 18", 6.8),
        P("M68 48 C84 40 108 40 124 48", 7.2),
        # Fluffy cascading outer wavy hair locks (simplified slightly from dense lines, bold & readable!)
        P("M32 84 C20 102 22 120 32 128 C20 140 24 160 40 168 C50 172 60 168 66 160", 7.2),
        P("M160 84 C172 102 170 120 160 128 C172 140 168 160 152 168 C142 172 132 168 126 160", 7.2),
        # Natural multi-strand layered anime bangs (user-loved v1.1.7 silhouette!)
        P("M42 106 C48 88 60 76 74 72 C68 86 68 98 76 106", 6.2),
        P("M74 72 C84 86 92 102 96 110 C100 98 106 84 114 74 C124 82 132 94 136 106", 6.2),
        P("M126 70 C140 76 150 92 152 106", 6.2),
        # Soft round chibi chin + collar hint
        P("M46 124 C48 150 68 164 96 164 C124 164 144 150 146 124", 7.0),
        P("M76 164 L96 176 L116 164", 6.4),
        # Big round glasses + bridge + cute anime eyes inside + sweet smile
        C(68, 128, 21, 6.8),
        C(124, 128, 21, 6.8),
        P("M89 126 Q96 122 103 126", 6.4),
        E(69, 129, 8.5, 9.5, 6.2),
        E(123, 129, 8.5, 9.5, 6.2),
        P("M90 148 Q96 154 102 148", 6.0),
    ],

    # 2. 枳生天气 (zhisheng_weather) — abstracted clean anime girl (li_tiaotiao hair style!) + bold sun-cloud clip
    "zhisheng_weather": [
        # Graceful long silky hair silhouette parted open at upper-right for weather clip
        P("M34 164 C24 136 26 94 34 64 C44 36 68 26 94 26 C108 26 120 30 130 38", 7.6),
        P("M156 80 C166 108 166 140 156 164", 7.6),
        # Natural vertical parted sweeping bangs (NOT a symmetric M-arch!)
        P("M46 100 C50 76 62 60 76 54 C70 74 74 90 84 96", 6.4),
        P("M86 54 C90 74 98 88 108 94 C112 78 118 66 124 58 C134 72 142 86 144 102", 6.4),
        # Soft chin + clean collar
        P("M52 114 C56 144 74 160 96 160 C118 160 136 144 140 114", 7.4),
        P("M74 160 L96 174 L118 160", 6.6),
        # Expressive calm anime eyes + gentle smile
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 8.5, 9.5, 6.4),
        E(118, 124, 8.5, 9.5, 6.4),
        P("M89 146 Q96 152 103 146", 6.2),
        # Bold crisp cloud + peeking sun hairclip at upper-right!
        P("M124 72 H158 C166 72 170 65 168 58 C166 52 160 50 154 51 C150 40 134 40 130 51 C121 52 117 60 119 67 C120 70 122 72 124 72 Z", 6.8),
        P("M148 39 C154 28 168 30 170 43", 6.2),
    ],

    # 3. BiliPai (bilipai) — KEEP user-praised v1.1.7 Blue Snow Maid design, cleanly boldened to 6.0-7.4px!
    "bilipai": [
        # Frilly maid headdress arching cleanly over top + inner band
        P("M42 74 C38 60 44 48 56 44 C60 32 72 26 84 28 C92 22 106 22 114 28 C126 26 138 32 142 44 C154 48 160 60 156 74", 7.0),
        P("M52 74 C56 44 74 34 99 34 C124 34 142 44 146 74", 6.8),
        # Cute side ribbon bows & flowing ribbon tails on left & right
        P("M46 76 L26 68 L22 86 L44 86 M32 88 L20 116", 6.4),
        P("M148 86 L168 82 L170 98 L150 98 M158 100 L166 126", 6.4),
        # Long flowing silky hair curtain
        P("M46 90 C34 118 26 148 22 174 M144 92 C156 120 164 150 168 174", 7.2),
        # User-loved delicate vertical anime bangs!
        P("M60 76 C56 88 58 98 64 104", 6.2),
        P("M68 68 C66 84 70 96 78 102 C80 90 84 78 90 68", 6.2),
        P("M92 64 C90 82 94 96 102 102 C106 90 112 78 118 68", 6.2),
        P("M122 72 C122 86 126 98 132 106", 6.2),
        # Soft graceful face + big sparkling anime eyes + sweet smile + maid collar bow
        P("M56 106 C58 134 72 154 96 156 C120 154 134 134 136 106", 7.0),
        P("M61 114 C68 106 82 106 89 114 M105 114 C113 106 126 106 133 114", 7.4),
        E(75, 123, 8.5, 9.5, 6.2),
        E(119, 123, 8.5, 9.5, 6.2),
        P("M89 142 Q96 148 103 142", 6.0),
        P("M72 156 Q96 168 122 156 M96 164 L82 174 M96 164 L110 174", 6.2),
    ],

    # 4. JMComicX (jmcomicx) — abstracted cute twin-tail anime girl w/ natural vertical bangs + bold whale badge!
    "jmcomicx": [
        # Clean head crown + bouncy flaring twin-tails
        P("M42 98 C38 52 60 30 96 30 C122 30 140 40 148 60", 7.6),
        P("M42 92 C22 110 22 142 34 166 M150 92 C170 110 170 142 158 166", 7.4),
        # Natural multi-strand vertical anime bangs (like li_tiaotiao!)
        P("M50 98 C54 74 64 58 78 52 C72 72 76 88 86 94", 6.4),
        P("M88 52 C92 72 100 86 110 92 C114 76 120 62 126 54 C134 68 140 84 142 98", 6.4),
        # Soft chibi face + bright sparkling anime eyes + cheeky little open smile
        P("M52 114 C56 146 74 162 96 162 C118 162 136 146 140 114", 7.4),
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 8.5, 9.5, 6.4),
        E(118, 124, 8.5, 9.5, 6.4),
        P("M86 144 H106 C104 156 88 156 86 144 Z", 6.2),
        # Bold unmistakable whale hairclip badge at upper-right!
        P("M130 62 C130 44 156 44 158 60 C158 72 138 74 130 66 M158 60 L170 50", 6.8),
    ],

    # 5. Matter (matter_kazusa) — clean bold Kazusa cat-ear bob medallion w/ diagonal hairclip
    "matter_kazusa": [
        C(96, 96, 74, 8.0),
        P("M52 92 L50 48 L80 66 C90 62 102 62 112 66 L142 48 L140 92", 7.4),
        P("M52 92 C46 116 56 140 76 148 C90 152 102 152 116 148 C136 140 146 116 140 92", 7.2),
        P("M82 68 C66 86 64 110 72 128 M92 70 C106 84 122 94 138 100", 6.8),
        P("M106 72 L126 88", 7.2),
        P("M76 114 Q84 108 92 114 M106 114 Q114 108 122 114", 6.8),
    ],

    # 6. 小豆 (xiaodou_ai) — KEEP user-praised v1.1.7 design cleanly boldened to 6.4-7.6px!
    "xiaodou_ai": [
        # Three iconic floating angled dashes above upper-right hair
        P("M132 24 L128 42 M152 30 L144 46 M168 48 L154 58", 7.4),
        # Voluminous glossy dome hair sweeping gracefully down both sides
        P("M28 164 C22 102 44 48 96 48 C148 48 170 102 164 164", 7.6),
        # User-loved asymmetric sweeping parted bangs & side-framing hair curtain
        P("M42 164 C38 128 48 92 66 80 C80 90 96 90 112 74 C124 90 140 98 150 90 C156 112 158 140 152 164", 6.8),
        # Soft round adorable chin & neat shirt collar
        P("M54 132 C64 152 80 160 96 160 C112 160 128 152 138 132", 7.2),
        P("M76 160 L96 174 L116 160", 6.6),
        # Big glossy anime eyes w/ curved upper lashes + sweet smile
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 9.0, 10.0, 6.4),
        E(120, 124, 9.0, 10.0, 6.4),
        P("M88 145 Q96 152 104 145", 6.4),
    ],

    # 7. 奇葩战斗家 (qipa_battle) — bold abstracted chibi fighter boy w/ twin goggles, spiky bang & big grin
    "qipa_battle": [
        P("M36 96 C32 48 60 28 96 28 C132 28 160 48 156 96", 7.6),
        C(66, 56, 20, 7.4),
        C(126, 56, 20, 7.4),
        P("M86 56 H106", 7.2),
        P("M42 88 L62 76 L76 92 L96 72 L114 92 L130 76 L150 88", 6.8),
        P("M38 108 C24 108 24 130 42 132 M154 108 C168 108 168 130 150 132", 7.0),
        P("M44 118 C50 154 70 168 96 168 C122 168 142 154 148 118", 7.6),
        C(72, 114, 11.5, 6.8),
        C(120, 114, 11.5, 6.8),
        P("M72 138 H120 C118 156 74 156 72 138 Z", 6.8),
    ],

    # 8. 摸了个快 (molegekuai) — abstracted soft straight-haired anime girl w/ natural bangs & cozy scarf!
    "molegekuai": [
        # Soft domed straight hair framing round cheeks
        P("M32 146 C26 94 42 28 96 28 C150 28 166 94 160 146", 7.6),
        # Natural vertical parted bangs (soft & adorable, NOT M-arch!)
        P("M46 102 C50 76 60 58 74 52 C68 74 72 90 82 96", 6.4),
        P("M86 52 C90 74 98 90 108 96 C112 78 118 62 126 54 C136 68 142 86 146 102", 6.4),
        # Soft round cheeks + big dreamy anime eyes + tiny surprised 'o' mouth
        P("M48 112 C52 138 68 152 96 152 C124 152 140 138 144 112", 7.2),
        P("M56 112 C64 104 80 104 86 112 M106 112 C112 104 128 104 136 112", 7.4),
        E(72, 122, 9.0, 9.5, 6.4),
        E(120, 122, 9.0, 9.5, 6.4),
        C(96, 139, 5.2, 6.2),
        # Plump cozy winter scarf wrapped cleanly across bottom
        P("M32 148 C58 168 134 168 160 148 M46 168 C76 178 116 178 146 168", 7.4),
    ],

    # 9. HookForVIP (hookforvip) — abstracted cute winking anime girl w/ natural bangs & soft rounded ribbon bow!
    "hookforvip": [
        # Soft rounded double-loop hair ribbon bow on upper-left
        P("M56 46 C42 30 24 38 30 52 C34 62 48 56 56 46 C64 34 80 34 78 48 C76 58 64 56 56 46", 6.8),
        # Long flowing silky hair curtain
        P("M38 66 C26 98 26 140 36 166 M78 32 C126 26 164 64 160 166", 7.6),
        # Natural vertical parted anime bangs
        P("M48 100 C52 76 64 62 78 56 C72 76 76 92 86 96", 6.4),
        P("M90 54 C94 74 102 88 112 94 C118 78 124 64 132 56 C140 70 146 86 146 102", 6.4),
        # Soft chin + clean collar
        P("M52 118 C56 148 74 162 96 162 C118 162 136 148 140 118", 7.4),
        P("M76 162 L96 174 L116 162", 6.6),
        # Big sparkling open left eye + playful '>' wink on right + sweet smile!
        P("M58 112 C66 104 80 104 88 112", 7.4),
        E(74, 123, 8.5, 9.5, 6.4),
        P("M132 110 L112 120 L132 130", 7.4),
        P("M88 144 Q96 151 104 144", 6.4),
    ],

    # 10. 取件婆婆 (qujian_popo) — bold abstracted cute grandma w/ kerchief, round glasses & parcel box!
    "qujian_popo": [
        P("M42 102 C32 68 46 22 96 20 C146 22 160 68 150 102 C138 118 118 124 96 124 C74 124 54 118 42 102 Z", 7.8),
        P("M56 74 C60 44 76 34 96 34 C116 34 132 44 136 74", 7.0),
        C(72, 86, 18, 7.2),
        C(120, 86, 18, 7.2),
        P("M90 86 H102", 6.8),
        D(73, 86, 4.8),
        D(119, 86, 4.8),
        P("M86 108 Q96 116 106 108", 6.6),
        R(48, 134, 96, 42, 8, 7.6),
        P("M96 134 V154 M48 154 H144", 6.8),
    ],

    # 11. bilimiao (bilimiao) — abstracted cute anime girl w/ cat-hat, Play badge & natural anime bangs!
    "bilimiao": [
        # Cute rounded cat-hat + bold Play button badge on upper-right!
        P("M34 72 C32 38 58 22 94 22 C106 22 118 24 126 28 M34 72 Q82 80 132 66", 7.6),
        P("M56 42 V54 M88 42 V54", 6.8),
        C(146, 46, 24, 7.4),
        P("M140 36 L158 46 L140 56 Z", 6.6),
        # Flowing anime side hair + natural vertical bangs (NOT M-arch!)
        P("M36 76 C26 108 26 142 36 168 M154 74 C164 106 164 142 154 168", 7.6),
        P("M48 98 L58 76 L68 98 L84 74 L98 98 L114 76 L126 98 L142 82", 6.4),
        # Round chibi chin + big sparkling eyes + cute cat smile ':3'
        P("M50 120 C56 150 74 164 96 164 C118 164 136 150 142 120", 7.4),
        P("M58 112 C66 104 80 104 88 112 M104 112 C112 104 126 104 134 112", 7.4),
        E(74, 123, 8.5, 9.5, 6.4),
        E(118, 123, 8.5, 9.5, 6.4),
        P("M84 146 Q90 153 96 146 Q102 153 108 146", 6.4),
    ],

    # 12. AcFun AC娘 (acfun_cn) — bold iconic abstracted AC-niang w/ twin round buns, side ribbons & pill eyes!
    "acfun_cn": [
        P("M58 54 C38 40 18 54 18 78 C18 98 34 110 52 106", 7.8),
        P("M134 54 C154 40 174 54 174 78 C174 98 158 110 140 106", 7.8),
        P("M44 108 L22 132 L48 136 M148 108 L170 132 L144 136", 7.2),
        P("M48 116 C44 70 62 40 96 40 C130 40 148 70 144 116", 7.8),
        P("M56 116 C54 88 64 70 76 62 C84 82 96 96 116 98 C112 84 112 72 118 66 C132 78 138 96 136 120", 7.2),
        P("M54 124 C62 152 78 164 96 164 C114 164 130 152 138 124", 7.6),
        P("M72 116 V132 M120 116 V132", 8.6),
        P("M88 144 Q96 151 104 144", 6.6),
    ],

    # 13. 漫画台 (manhuatai_cn) — bold abstracted hamster-ear chibi w/ twin 4-point star eyes & open manga book!
    "manhuatai_cn": [
        P("M48 64 C36 48 40 28 56 26 C70 24 80 36 78 52", 7.6),
        P("M144 64 C156 48 152 28 136 26 C122 24 112 36 114 52", 7.6),
        P("M46 62 C62 44 130 44 146 62 C158 80 160 106 152 128 M46 62 C34 80 32 106 40 128", 7.6),
        P("M54 84 L70 64 L82 82 L96 60 L110 82 L122 64 L138 84", 6.6),
        P("M70 90 Q73 104 86 108 Q73 112 70 126 Q67 112 54 108 Q67 104 70 90 Z", 6.6),
        P("M122 90 Q125 104 138 108 Q125 112 122 126 Q119 112 106 108 Q119 104 122 90 Z", 6.6),
        P("M24 134 L96 146 L168 134 V166 L96 176 L24 166 Z M96 146 V176", 7.6),
    ],

    # 14. QQ飞车 小橘子 (qq_speed_cn) — abstracted cute anime racer girl w/ sleek peaked racing cap & natural bangs!
    "qq_speed_cn": [
        # Sleek peaked racing cap dome + dynamic visor + chevron speed emblem
        P("M40 76 C38 38 64 22 96 22 C128 22 154 38 152 76", 7.6),
        P("M26 84 Q96 58 166 84", 7.8),
        P("M84 44 L96 56 L108 44", 6.8),
        # Flowing racer side hair + natural vertical parted bangs + soft chin
        P("M40 86 C30 116 34 146 46 168 M152 86 C162 116 158 146 146 168", 7.6),
        P("M50 100 L64 78 L78 96 L96 74 L112 96 L128 78 L142 100", 6.4),
        P("M52 118 C58 148 76 162 96 162 C116 162 134 148 140 118", 7.4),
        P("M76 162 L96 174 L116 162", 6.6),
        # Big vibrant confident anime eyes + cheerful smile
        P("M58 112 C66 104 80 104 88 112 M104 112 C112 104 126 104 134 112", 7.4),
        E(74, 123, 8.5, 9.5, 6.4),
        E(118, 123, 8.5, 9.5, 6.4),
        P("M86 144 Q96 152 106 144", 6.6),
    ],

    # 15. 火影忍者 (naruto_kihan) — bold iconic abstracted Naruto: 5 clean hair spikes, Konoha swirl headband & whiskers!
    "naruto_kihan": [
        P("M36 66 L26 42 L56 46 L68 20 L96 40 L124 20 L136 46 L166 42 L156 66", 7.6),
        P("M38 66 Q96 56 154 66 V92 Q96 82 38 92 Z", 7.6),
        P("M96 76 C90 70 84 76 90 81 C98 85 106 78 102 70 C98 64 84 66 82 74 M104 78 L114 80", 6.4),
        P("M44 94 C48 138 68 164 96 168 C124 164 144 138 148 94", 7.6),
        P("M56 108 L84 114 M136 108 L108 114", 7.4),
        D(72, 122, 5.6),
        D(120, 122, 5.6),
        P("M82 148 Q96 157 110 148", 6.8),
        P("M44 128 L64 132 M48 142 L66 144 M148 128 L128 132 M144 142 L126 144", 6.4),
    ],

    # 16. 第五人格 园丁 (identity_v) — bold iconic abstracted Gardener doll: straw hat + stitched button eyes!
    "identity_v": [
        P("M48 68 C54 30 138 30 144 68", 7.6),
        P("M20 82 Q96 56 172 82 Q96 72 20 82 Z", 7.6),
        P("M44 86 C36 114 40 144 52 162 M148 86 C156 114 152 144 140 162", 7.4),
        P("M52 106 C56 144 74 162 96 162 C118 162 136 144 140 106", 7.4),
        C(72, 114, 15.5, 7.2),
        P("M64 114 H80 M72 106 V122", 6.2),
        C(120, 114, 15.5, 7.2),
        P("M112 114 H128 M120 106 V122", 6.2),
        P("M88 142 Q96 148 104 142", 6.4),
    ],

    # 17. 阴阳师 神乐 (onmyoji_cn) — abstracted Heian shrine maiden w/ real notched hime-cut bangs, blossom & kimono!
    "onmyoji_cn": [
        # Domed hime-cut hair + straight blunt side locks
        P("M34 164 C28 104 42 34 96 32 C150 34 164 104 158 164", 7.6),
        # Real anime hime-cut bangs (clean vertical parted locks, NOT a flat bar!)
        P("M50 92 L62 66 L72 94 L88 64 L98 94 L114 66 L124 94 L142 78", 6.4),
        # Soft maiden face + blunt side framing + kimono V-collar
        P("M52 100 C54 138 72 156 96 158 C120 156 138 138 140 100", 7.4),
        P("M62 174 L96 158 L130 174", 7.0),
        # Bold stylized sakura blossom ornament on upper-left
        C(46, 56, 14, 7.0),
        D(46, 56, 4.2),
        # Big expressive maiden anime eyes + cute tiny 'o' mouth
        P("M58 110 C66 102 80 102 88 110 M104 110 C112 102 126 102 134 110", 7.4),
        E(74, 121, 8.5, 9.5, 6.4),
        E(118, 121, 8.5, 9.5, 6.4),
        C(96, 142, 4.8, 6.2),
    ],

    # 18. SukiSU Ultra (sukisu_ultra) — abstracted cute smug cat-girl w/ natural anime bangs & half-lidded eyes!
    "sukisu_ultra": [
        # Perky pointed cat ears + flowing side hair
        P("M36 86 L30 30 L72 52 C86 46 106 46 120 52 L162 30 L156 86", 7.6),
        P("M36 86 C26 112 28 144 40 166 M156 86 C166 112 164 144 152 166", 7.4),
        # Natural anime bangs (NOT a symmetric M-arch!)
        P("M46 98 L62 72 L76 94 L96 68 L114 94 L130 72 L146 98", 6.4),
        P("M52 118 C58 148 76 162 96 162 C116 162 134 148 140 118", 7.4),
        P("M78 164 L96 174 L114 164", 6.6),
        # Iconic bold smug half-lidded anime eyes + cheeky cat smile ':3'
        P("M56 112 H88 M104 112 H136", 7.6),
        P("M60 114 C60 129 84 129 84 114 M108 114 C108 129 132 129 132 114", 6.6),
        P("M84 142 Q90 150 96 142 Q102 150 108 142", 6.6),
    ],

    # 19. 豆包无水印解析 (doubao_nowm) — sleek bob-hair anime girl w/ natural parted bangs & 4-point star!
    "doubao_nowm": [
        P("M156 26 Q158 40 172 42 Q158 44 156 58 Q154 44 140 42 Q154 40 156 26 Z", 6.6),
        # Sleek voluminous chin-length bob curving smoothly inward
        P("M32 140 C26 92 42 32 96 32 C150 32 166 92 160 140 C156 156 142 164 128 164", 7.6),
        P("M32 140 C36 156 50 164 64 164", 7.6),
        # Natural vertical parted anime bangs (matching beloved li_tiaotiao!)
        P("M48 100 C52 76 62 60 76 54 C70 74 74 90 84 96", 6.4),
        P("M86 54 C90 74 98 88 108 94 C112 78 118 64 126 56 C134 68 142 84 144 100", 6.4),
        # Soft chin + clean collar
        P("M54 116 C58 146 74 160 96 160 C118 160 134 146 138 116", 7.4),
        P("M76 160 L96 174 L116 160", 6.6),
        # Big bright sparkling anime eyes + sweet smile
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 8.5, 9.5, 6.4),
        E(118, 124, 8.5, 9.5, 6.4),
        P("M88 144 Q96 151 104 144", 6.4),
    ],

    # 20. 恋与深空 (lysk_love) — handsome bold anime bishounen w/ natural windswept bangs & star!
    "lysk_love": [
        P("M158 24 Q160 36 172 38 Q160 40 158 52 Q156 40 144 38 Q156 36 158 24 Z", 6.4),
        # Sleek windswept bishounen hair silhouette & downward side locks
        P("M36 108 C30 66 50 24 96 22 C140 24 162 60 156 108", 7.6),
        P("M36 108 C34 124 40 138 50 146 M156 108 C158 124 152 138 142 146", 6.8),
        # Handsome natural asymmetric windswept downward bangs!
        P("M48 92 C56 66 72 48 88 42 C78 68 76 86 82 98", 6.4),
        P("M92 42 C96 66 104 84 114 96 C118 78 122 60 128 48 C138 62 144 80 144 98", 6.4),
        # Sculpted sharp jawline + high-collar neckline
        P("M48 106 C50 136 70 156 96 162 C122 156 142 136 144 106", 7.4),
        P("M62 176 L96 162 L130 176", 7.0),
        # Cool refined anime eyes + slight smirk
        P("M56 108 L86 112 M136 108 L106 112", 7.4),
        E(73, 120, 7.5, 6.5, 6.4),
        E(119, 120, 7.5, 6.5, 6.4),
        P("M86 144 Q96 149 106 142", 6.4),
    ],

    # 21. 李跳跳 (li_tiaotiao_cn) — KEEP user-praised v1.1.7 exact design, cleanly boldened from 4.8-6.2 to 6.4-7.8px!
    "li_tiaotiao_cn": [
        # Graceful long silky flowing hair curving softly outward at shoulder tips
        P("M36 164 C24 142 26 98 34 66 C44 36 68 24 96 24 C124 24 148 36 158 66 C166 98 168 142 156 164", 7.8),
        P("M48 154 C40 132 42 104 50 86 M144 154 C152 132 150 104 142 86", 6.8),
        # User-loved airy natural vertical parted bangs!
        P("M52 98 C56 76 66 60 80 54 C74 74 78 90 88 96", 6.4),
        P("M90 54 C94 74 102 88 112 94 C116 78 120 64 126 56 C134 68 140 84 142 98", 6.4),
        # Soft cheerful face contour & rounded Peter Pan collar
        P("M54 112 C56 142 74 158 96 158 C118 158 136 142 138 112", 7.4),
        P("M74 158 C78 172 90 174 96 164 C102 174 114 172 118 158", 6.6),
        # Bright joyful anime eyes w/ curved lashes + warm happy smile
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 9.0, 10.0, 6.4),
        E(118, 124, 9.0, 10.0, 6.4),
        P("M86 142 Q96 151 106 142", 6.6),
    ],

    # 22. PP猫 (ppcat) — bold abstracted chibi cat-girl w/ prominent Santa hat & natural downward anime bangs!
    "ppcat": [
        # Prominent tilted Santa hat w/ pompom + twin cat ears peeking out
        P("M54 56 C70 16 122 12 150 42 L136 62", 7.6),
        C(156, 50, 10, 7.2),
        P("M48 68 Q96 48 144 68", 7.6),
        P("M40 88 L32 46 L62 62 M152 88 L160 46 L130 62", 7.4),
        # Flowing hair + natural downward parted bangs (NOT M-arch!)
        P("M40 88 C28 116 28 146 40 166 M152 88 C164 116 164 146 152 166", 7.6),
        P("M48 100 L64 74 L78 96 L96 70 L114 96 L128 74 L144 100", 6.4),
        P("M52 118 C58 148 76 162 96 162 C116 162 134 148 140 118", 7.4),
        # Big cute anime eyes + tiny surprised 'o' mouth
        P("M58 112 C66 104 80 104 88 112 M104 112 C112 104 126 104 134 112", 7.4),
        E(74, 124, 8.5, 9.5, 6.4),
        E(118, 124, 8.5, 9.5, 6.4),
        C(96, 146, 5.0, 6.4),
    ],

    # 23. 时代图书馆 (shidai_lib) — bold abstracted twin-tail anime girl w/ fuller bouncing twin-tails & collar!
    "shidai_lib": [
        # Clean head crown + bold fuller bouncing twin-tails on both sides
        P("M46 96 C42 48 64 26 96 26 C128 26 150 48 146 96", 7.6),
        P("M46 66 C24 60 14 114 26 164 C36 154 40 132 42 108", 7.6),
        P("M146 66 C168 60 178 114 166 164 C156 154 152 132 150 108", 7.6),
        # Classic neat anime vertical-notched straight bangs (clean & adorable!)
        P("M48 94 L62 72 L72 94 L96 70 L120 94 L130 72 L144 94", 6.4),
        # Soft chin + Peter Pan collar
        P("M50 106 C52 142 70 158 96 158 C122 158 140 142 142 106", 7.4),
        P("M72 158 C78 174 90 174 96 164 C102 174 114 174 120 158", 6.6),
        # Big bright sparkling anime eyes + sweet smile
        P("M58 112 C66 103 80 103 88 112 M104 112 C112 103 126 103 134 112", 7.4),
        E(74, 123, 8.5, 9.5, 6.4),
        E(118, 123, 8.5, 9.5, 6.4),
        P("M88 144 Q96 151 104 144", 6.4),
    ],

    # 24. 曦语 (xiyu) — bold abstracted cat-ear anime girl w/ side bows, natural bangs & shy hands!
    "xiyu": [
        P("M40 84 L34 30 L74 52 C88 46 104 46 118 52 L158 30 L152 84", 7.6),
        P("M40 86 C28 114 28 146 38 168 M152 86 C164 114 164 146 154 168", 7.6),
        P("M40 86 L24 98 M152 86 L168 98", 7.0),
        # Natural downward layered anime bangs
        P("M48 100 L64 72 L78 96 L96 68 L114 96 L128 72 L144 100", 6.4),
        P("M52 114 C56 142 68 154 82 158 M140 114 C136 142 124 154 110 158", 7.2),
        # Big bright sparkling anime eyes + shy mittens covering mouth cleanly
        P("M58 110 C66 102 80 102 88 110 M104 110 C112 102 126 102 134 110", 7.4),
        E(74, 121, 8.5, 9.5, 6.4),
        E(118, 121, 8.5, 9.5, 6.4),
        P("M72 168 L76 144 C82 138 92 140 96 148 C100 140 110 138 116 144 L120 168", 7.0),
    ],

    # 25. 腾讯动漫 (qq_comic_cn) — bold abstracted chibi anime girl wearing tilted artist beret & natural bangs!
    "qq_comic_cn": [
        # Bold iconic tilted artist beret + beret stem
        P("M34 72 C34 36 74 22 116 28 C154 34 168 58 156 80 C134 62 68 62 34 72 Z", 7.6),
        P("M104 26 L108 16", 7.4),
        # Flowing bob hair + natural vertical parted anime bangs!
        P("M42 80 C30 110 30 142 42 164 M150 84 C162 112 162 142 150 164", 7.6),
        P("M50 100 C54 78 66 64 80 62 C74 80 78 92 88 96", 6.4),
        P("M90 62 C94 80 102 92 114 96 C118 82 124 70 132 68 C140 78 144 90 144 102", 6.4),
        # Soft chin + Peter Pan collar
        P("M54 118 C60 146 76 158 96 158 C116 158 132 146 138 118", 7.4),
        P("M74 158 C80 172 90 172 96 164 C102 172 112 172 118 158", 6.6),
        # Big bright sparkling anime eyes + sweet smile
        P("M58 112 C66 103 80 103 88 112 M104 112 C112 103 126 103 134 112", 7.4),
        E(74, 123, 8.5, 9.5, 6.4),
        E(118, 123, 8.5, 9.5, 6.4),
        P("M88 144 Q96 151 104 144", 6.4),
    ],
}


def main():
    only = set(sys.argv[1:]) or None
    w1 = generate_bold_traced_4(only)
    w2 = 0
    for name, els in I.items():
        if only and name not in only:
            continue
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
            + "".join(els)
            + "</svg>\n"
        )
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        w2 += 1
    print(f"wrote {w1} bold-traced + {w2} goldilocks-abstracted = {w1 + w2} anime SVGs to {OUT}")


if __name__ == "__main__":
    main()
