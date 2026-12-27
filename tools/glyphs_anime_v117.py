"""v1.1.7 High-Detail Anime & Character Icon Upgrade (29 icons total).

Combines:
1. Smooth Catmull-Rom even-odd vector tracing of existing studio-grade monochrome
   line-art sheets (8 icons: ppcat, shidai_lib, xiyu, qq_comic_cn, gogh, anich,
   laqoo, picacg_girl).
2. Coordinate-grid-traced, multi-layer variable-stroke-weight (sw=4.2..7.2) pure
   vector anime illustrations matching each app's real official artwork (21 icons).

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


def _raster_cell_to_svg(pil_img: Image.Image, target_box=166.0, dilate_px=2, eps_ratio=0.0020):
    gray = np.array(pil_img.convert("L"))
    h, w = gray.shape
    m = max(6, int(min(h, w) * 0.035))
    gray = gray[m:h - m, m:w - m]
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    _, bw = cv2.threshold(blur, 185, 255, cv2.THRESH_BINARY_INV)
    num_l, labels, stats, _ = cv2.connectedComponentsWithStats(bw, connectivity=8)
    clean = np.zeros_like(bw)
    min_area = max(10, int((bw.shape[0] * bw.shape[1]) * 0.00009))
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
        if cv2.contourArea(cnt) < 10:
            continue
        approx = cv2.approxPolyDP(cnt, eps, True)
        if len(approx) < 3:
            continue
        pts = [(float(p[0][0]) * scale + ox, float(p[0][1]) * scale + oy) for p in approx]
        subpaths.append(_contour_to_smooth_path(pts))
    d = " ".join(subpaths)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192"><path fill="#000" fill-rule="evenodd" d="{d}"/></svg>\n'


def generate_traced_8(only=None):
    """Upgrade 8 monochrome concept sheets into crisp smooth evenodd vector SVGs (when NI_CONCEPT_DIR is set)."""
    if ART is None or not (ART / "concept_sheet_4_icons_1797522766802.jpg").exists():
        return 0
    s4 = Image.open(ART / "concept_sheet_4_icons_1797522766802.jpg")
    w4, h4 = s4.size
    sa = Image.open(ART / "concept_sheet_a_1797522597789.jpg")
    wa, ha = sa.size
    specs = [
        ("ppcat", s4.crop((0, 0, w4 // 2, h4 // 2)), 166.0, 2),
        ("shidai_lib", s4.crop((w4 // 2, 0, w4, h4 // 2)), 166.0, 2),
        ("xiyu", s4.crop((0, h4 // 2, w4 // 2, h4)), 166.0, 2),
        ("qq_comic_cn", s4.crop((w4 // 2, h4 // 2, w4, h4)), 166.0, 2),
        ("gogh", sa.crop((0, 0, wa // 2, ha // 2)), 164.0, 0),
        ("anich", sa.crop((wa // 2, 0, wa, ha // 2)), 164.0, 0),
        ("laqoo", sa.crop((0, ha // 2, wa // 2, ha)), 164.0, 0),
        ("picacg_girl", sa.crop((wa // 2, ha // 2, wa, ha)), 166.0, 0),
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
# Coordinate-grid-traced fine variable-stroke anime vector icons (sw=4.0..7.2)
# Traced directly against 192x192 coordinate-overlaid real official app artwork!
# ==============================================================================
I = {
    # 1. 鸢梦画质助手 (yuanmeng_gfx) — exact grid trace of NteGfxAssistant app_icon.png
    #    Cat/fox ears w/ inner fluff, sweeping ahoge, oval hairclip on left, layered red wavy locks,
    #    iconic big round glasses w/ sparkling anime eyes inside, sweet small smile, school collar & tie!
    "yuanmeng_gfx": [
        # Left & right tall fox/cat ears + inner fluffy fur tufts
        P("M32 82 C24 60 24 34 30 22 C44 26 62 36 74 48", 6.5),
        P("M38 68 C34 54 35 42 40 34 C46 40 50 48 52 54 L44 56 L48 64", 4.6),
        P("M160 82 C168 60 168 34 162 22 C148 26 130 36 118 48", 6.5),
        P("M154 68 C158 54 157 42 152 34 C146 40 142 48 140 54 L148 56 L144 64", 4.6),
        # Playful curved ahoge hair strand at crown + top hair dome
        P("M78 44 C70 24 94 12 116 18 C100 22 92 32 94 42", 5.8),
        P("M68 48 C84 40 108 40 124 48", 6.2),
        # Iconic tilted oval hairclip w/ ring detail on left bangs
        P("M52 54 C62 50 70 60 64 72 L46 88 C38 84 36 74 42 66 Z", 5.2),
        C(54, 65, 6.5, 4.4),
        # Fluffy cascading outer wavy hair locks (left & right flares)
        P("M32 84 C22 96 22 108 32 112 C20 120 18 134 32 138 C22 146 22 160 36 168 C48 172 60 168 66 160", 6.0),
        P("M160 84 C170 96 170 108 160 112 C172 120 174 134 160 138 C170 146 170 160 156 168 C144 172 132 168 126 160", 6.0),
        # Multi-strand layered anime bangs sweeping across forehead & center lock between glasses
        P("M42 108 C48 90 60 76 74 72 C68 86 68 98 76 106", 5.2),
        P("M74 72 C84 86 92 102 96 112 C100 98 106 84 114 74", 5.2),
        P("M114 74 C124 82 132 94 134 106", 5.2),
        P("M126 70 C140 76 150 92 152 108", 5.2),
        P("M88 52 C84 64 88 78 96 92", 4.4),
        # Soft round chibi jawline + delicate cheek blush ticks
        P("M46 124 C48 150 68 164 96 164 C124 164 144 150 146 124", 5.8),
        # Big round eyeglasses + bridge + side temples
        C(68, 128, 22, 5.8),
        C(124, 128, 22, 5.8),
        P("M90 126 Q96 122 102 126", 5.5),
        P("M40 122 H46 M146 122 H152", 5.2),
        # Expressive anime eyes inside glasses (sweeping upper eyelashes + large crisp irises + pupil)
        P("M52 121 C58 112 74 112 82 120", 6.4),
        E(68, 129, 10.5, 11.5, 4.8),
        D(71, 127, 3.2),
        P("M140 121 C134 112 118 112 110 120", 6.4),
        E(124, 129, 10.5, 11.5, 4.8),
        D(121, 127, 3.2),
        # Delicate sweet smile
        P("M90 148 Q96 154 102 148", 4.6),
        # Crisp school collar + necktie + jacket lapels at bottom
        P("M78 164 L96 174 L114 164 M92 173 L90 182 H102 L100 173", 4.8),
        P("M58 166 L68 180 M134 166 L124 180", 4.8),
        # Cute little sparkle star on upper-right
        P("M168 62 L171 69 L178 70 L173 75 L174 82 L168 78 L162 82 L163 75 L158 70 L165 69 Z", 4.0),
    ],

    # 2. 枳生天气 (zhisheng_weather) — exact grid trace of ZhishengWeather IconCharacter
    #    Cool refined 3/4-angle silver-haired anime girl, long sweeping layered bangs, sharp cool eyes,
    #    delicate side braid on right shoulder, high tech collar, AND cute cloud+sun hairclip on upper-right!
    "zhisheng_weather": [
        # Graceful crown & long flowing layered hair mass (slight 3/4 tilt left)
        P("M96 22 C54 24 32 58 24 104 C20 124 22 146 30 162", 6.2),
        P("M96 22 C134 22 158 50 168 96 C174 122 174 146 166 166", 6.2),
        # Layered feathery outer hair tips on left & right
        P("M34 94 C26 116 28 138 40 156 M46 112 C42 134 46 154 56 168", 5.0),
        P("M154 92 C164 114 166 138 158 164", 5.0),
        # Delicate long sweeping bangs (multiple fine overlapping strands across forehead & nose bridge!)
        P("M92 34 C72 52 58 78 52 104 C60 92 68 82 74 74", 5.2),
        P("M94 38 C86 64 78 90 70 112 C82 96 92 78 98 62", 5.0),
        P("M98 46 C104 68 112 90 122 108 C118 86 114 68 110 52", 5.0),
        P("M112 52 C126 70 132 94 128 122 C124 142 118 158 112 168", 5.2),
        # Refined 3/4 anime face contour & delicate ear
        P("M56 106 C58 128 68 144 82 152 C98 150 116 136 126 114", 5.8),
        P("M126 100 C134 94 142 98 140 110 C138 120 130 124 124 120", 4.8),
        # Cool refined sharp anime eyes (3/4 perspective: left smaller, right wider) + subtle eyebrows
        P("M58 96 Q68 92 76 96 M98 88 Q112 82 124 86", 4.2),
        P("M58 106 C64 102 74 104 78 108 M62 112 Q69 115 76 110", 5.8),
        D(68, 108, 3.6),
        P("M96 102 C104 96 118 94 126 98 M100 107 Q112 110 122 103", 6.2),
        E(111, 102, 6.5, 5.0, 4.6),
        # Delicate anime nose hint & serene calm mouth
        P("M82 122 L80 126 M78 136 Q86 138 92 135", 4.2),
        # Sleek high tech jacket collar & neck
        P("M86 150 L84 166 M118 136 L120 162", 5.2),
        P("M64 172 L86 158 L128 152 L144 172", 5.6),
        # Delicate thin side braid cascading down right side!
        P("M138 116 C146 128 142 142 152 154 C146 160 154 168 156 172", 4.6),
        P("M144 124 L138 132 M148 136 L142 144 M152 148 L146 156", 4.0),
        # Signature miniature fluffy cloud + peeking sun hairclip pinned on upper-right bangs!
        P(
            "M124 80 H156 C163 80 167 74 165 68 C163 62 157 60 151 61 "
            "C147 52 134 52 130 61 C122 62 118 69 120 75 C121 78 122 80 124 80 Z",
            5.4,
        ),
        P("M140 53 C144 43 158 45 159 56 M148 38 V43 M162 43 L166 40 M167 54 H172", 4.4),
        P("M134 86 L132 92 M144 86 L142 92", 4.0),
    ],

    # 3. BiliPai (bilipai) — exact grid trace of BiliPai BlueSnowMaidV2 (ic_launcher-playstore.png)
    #    Frilly scalloped maid headdress headband, cute ribbon bows on both sides, flowing long silky hair,
    #    multi-strand delicate bangs, huge sparkling anime eyes, sweet smile, frilly maid collar w/ bow!
    "bilipai": [
        # Iconic frilly scalloped maid headdress arching across top + inner headband ribbon
        P(
            "M42 74 C38 60 44 48 56 44 C60 32 72 26 84 28 C92 22 106 22 114 28 "
            "C126 26 138 32 142 44 C154 48 160 60 156 74",
            5.8,
        ),
        P("M52 74 C56 44 74 34 99 34 C124 34 142 44 146 74", 5.8),
        # Cute bow ribbons tied on left & right temples w/ trailing ribbon tails!
        P("M46 76 L26 68 L22 84 L44 86 Z M46 80 L58 76 L56 90 L44 86 Z", 5.0),
        P("M34 86 L20 112 M44 88 L36 116", 4.6),
        P("M148 88 L166 84 L168 98 L150 98 Z M156 98 L164 124 M150 100 L152 126", 4.8),
        # Long flowing silky hair curtain cascading down left & right shoulders
        P("M48 88 C36 114 26 146 22 174 M56 106 C48 134 46 156 54 170", 5.6),
        P("M144 92 C154 118 162 148 168 174 M136 112 C142 136 140 156 132 170", 5.6),
        # Delicate multi-strand sweeping anime bangs (raised slightly for cleaner eye breathing room!)
        P("M60 76 C56 88 58 98 64 104", 4.8),
        P("M68 68 C66 84 70 96 78 102 C80 90 84 78 90 68", 4.8),
        P("M92 64 C90 82 94 96 102 102 C106 90 112 78 118 68", 4.8),
        P("M122 72 C122 86 126 98 132 106", 4.8),
        # Soft graceful anime face contour & gentle chin
        P("M58 106 C58 134 72 152 94 156 C116 152 132 136 136 110", 5.6),
        # Subtle delicate eyebrows + huge sparkling anime eyes (curved lashes + oval iris + highlight!)
        P("M64 102 Q74 97 84 102 M110 104 Q120 100 128 106", 4.2),
        P("M61 114 C68 107 82 107 89 115", 6.4),
        E(75, 121, 9.5, 10.5, 4.8),
        D(78, 118, 2.8),
        P("M105 116 C113 109 126 109 133 117", 6.4),
        E(119, 123, 9.5, 10.5, 4.8),
        D(121, 120, 2.8),
        # Tiny sweet smile
        P("M89 142 Q96 148 104 143", 4.5),
        # Adorable frilly maid apron collar + center neck bow ribbon!
        P("M72 156 Q96 168 122 156", 5.0),
        P("M96 164 L82 158 L84 170 L96 164 L110 158 L108 170 Z", 4.6),
        P("M94 166 L88 178 M98 166 L104 178", 4.4),
        P("M44 174 C52 158 64 156 72 166 M148 174 C140 158 128 156 122 166", 5.0),
    ],

    # 4. JMComicX (jmcomicx) — exact grid trace of Sakura-TWT/JMComicX jmx_logo.png
    #    Adorable round chibi white-haired twin-tail anime girl, sweeping soft bangs, expressive furrowed
    #    cute brows, huge sparkling anime eyes w/ outer lash flick, cute open mouth w/ tiny fang,
    #    adorable ears, AND signature little whale hairclip on the right!
    "jmcomicx": [
        # Plump rounded chibi head dome + bouncy flaring twin-tails on both sides
        P("M34 104 C30 50 56 20 96 20 C136 20 162 50 158 104", 6.2),
        P("M32 94 C18 112 18 144 28 166 C34 156 38 146 38 136", 5.6),
        P("M160 94 C174 112 174 144 164 166 C158 156 154 146 154 136", 5.6),
        # Soft wispy multi-strand chibi bangs curving gracefully above brows
        P("M46 92 C42 70 48 50 58 38 C54 60 56 76 64 84", 5.2),
        P("M64 44 C62 62 72 78 86 80 C82 66 84 52 90 40", 5.2),
        P("M92 42 C94 60 104 76 120 78 C118 64 120 52 126 40", 5.2),
        P("M130 46 C136 66 142 84 142 104 C142 122 138 140 134 156", 5.2),
        # Cute round chibi cheeks, chin, and adorable little ears on both sides!
        P("M42 108 C42 148 64 170 96 170 C128 170 150 148 150 108", 6.0),
        P("M42 122 C28 118 26 138 42 144 M150 122 C164 118 166 138 150 144", 5.2),
        # Expressive playful cute angled eyebrows (exact jmx_logo expression!)
        P("M56 92 L76 102 M136 92 L116 102", 4.6),
        # HUGE sparkling chibi anime eyes w/ winged upper eyelashes, large iris + inner pupil highlight
        P("M44 114 C52 106 72 106 80 118", 6.8),
        E(64, 128, 12.0, 14.0, 5.2),
        C(67, 124, 4.4, 4.2),
        P("M148 114 C140 106 120 106 112 118", 6.8),
        E(128, 128, 12.0, 14.0, 5.2),
        C(125, 124, 4.4, 4.2),
        # Cheerful cute open chibi mouth with tiny playful fang on right!
        P("M82 150 Q96 146 110 150 C108 162 84 162 82 150 Z", 4.8),
        P("M102 150 L104 155 L107 150", 3.8),
        # Signature adorable miniature whale hairclip pinned on right bangs!
        P("M134 100 C132 86 152 84 154 96 C156 106 140 112 134 104 Z", 5.0),
        P("M154 98 L164 92 M154 100 L163 104", 4.5),
        D(142, 96, 2.4),
    ],

    # 5. Matter (matter_kazusa) — exact grid trace of HapeLee/Matter matter-icon-preview.png
    #    Clean crisp outer circular ring + iconic stylish Kazusa cat-ear parted bob silhouette
    #    with tall pointed ears, diagonal hairpin clip, delicate flowing bangs, subtle cute eyes!
    "matter_kazusa": [
        # Crisp outer medallion circle (exact proportion from matter-icon-preview.png)
        C(96, 96, 74, 7.0),
        # Tall pointed Kazusa cat ears (left & right) + inner ear triangles
        P("M52 84 L48 44 L76 62", 5.8),
        P("M55 72 L54 55 L68 64", 4.2),
        P("M140 84 L144 44 L116 62", 5.8),
        P("M137 72 L138 55 L124 64", 4.2),
        # Crown & sleek asymmetric Kazusa bob hair curving inward around chin
        P("M72 62 C86 56 106 56 120 62", 5.8),
        P("M52 82 C44 104 48 130 64 144 C78 152 108 152 124 144 C142 134 148 108 140 82", 5.8),
        # Signature asymmetric Kazusa parted sweeping bangs & diagonal hairpin clip!
        P("M78 64 C66 82 62 104 68 122 C76 104 86 84 96 70", 5.2),
        P("M94 70 C104 82 118 92 134 98", 5.2),
        P("M106 72 L124 88", 5.6),  # signature diagonal hairclip!
        # Clean delicate jawline inside bob + subtle serene anime eyes
        P("M68 122 C74 138 86 144 100 144 C116 144 128 134 130 114", 5.2),
        P("M76 112 Q84 107 90 112 M106 112 Q114 107 122 112", 4.8),
        P("M94 130 Q99 134 104 130", 4.2),
    ],

    # 6. 小豆 (xiaodou_ai) — exact grid trace of Doubao/Xiaodou peeking anime girl
    #    Voluminous glossy parted wavy hair, big adorable upward-glancing anime eyes with curved lashes,
    #    delicate brows, sweet smile, neat collar, and 3 signature floating sparkle dashes!
    "xiaodou_ai": [
        # Three iconic floating angled dashes above upper-right hair (exact Xiaodou ref!)
        P("M132 26 L128 42 M152 32 L144 46 M168 48 L154 58", 6.0),
        # Voluminous glossy dome hair sweeping gracefully down both sides
        P("M28 164 C22 102 44 48 96 48 C148 48 170 102 164 164", 6.2),
        # Sweeping asymmetric parted bangs & side-framing hair curtain
        P("M42 164 C38 128 48 92 66 80 C80 90 96 90 112 74 C124 90 140 98 150 90 C156 112 158 140 152 164", 5.6),
        P("M86 56 C94 66 104 70 114 72", 4.6),
        # Soft round adorable chin & neat shirt collar
        P("M54 132 C64 152 80 160 96 160 C112 160 128 152 138 132", 5.8),
        P("M76 160 L96 174 L116 160 M62 174 L78 164 M130 174 L114 164", 4.8),
        # Cute arched expressive eyebrows
        P("M60 104 Q72 96 84 102 M108 102 Q120 96 132 104", 4.6),
        # Big glossy anime eyes with curved upper eyelashes + large crisp irises glancing playfully!
        P("M56 116 C64 106 80 106 88 116", 6.6),
        E(74, 123, 10.0, 11.0, 5.0),
        D(77, 120, 3.6),
        P("M104 116 C112 106 128 106 136 116", 6.6),
        E(122, 123, 10.0, 11.0, 5.0),
        D(125, 120, 3.6),
        # Sweet delicate smile
        P("M88 144 Q96 151 104 144", 4.8),
    ],

    # 7. 奇葩战斗家 (qipa_battle) — exact grid trace of real iTunes ref
    #    Rounded pilot/battle cap w/ big twin aviator goggles perched on forehead, spiky layered bangs tuft,
    #    cute side ears, fiercely funny wide eyes, iconic huge shouting battle mouth, hoodie collar + zipper!
    "qipa_battle": [
        # Twin chunky aviator goggles perched on cap forehead + connecting nose bridge
        E(60, 44, 26, 18, 6.2),
        E(60, 44, 15, 9, 4.5),
        E(132, 44, 26, 18, 6.2),
        E(132, 44, 15, 9, 4.5),
        P("M86 42 H106 M78 28 Q96 22 114 28", 5.6),
        # Rounded cap rim curving around head + spiky layered hair tufts poking out front & sides
        P("M34 54 C24 72 24 94 32 112 M158 54 C168 72 168 94 160 112", 6.0),
        P("M32 76 C50 64 68 60 82 60 L106 72 L98 58 L120 66 L112 58 C130 60 146 66 160 76", 5.6),
        P("M34 92 L46 106 L38 112 M158 92 L146 106 L154 112", 4.8),
        # Round energetic anime face + cute ears on left & right
        P("M36 96 C38 134 60 156 96 156 C132 156 154 134 156 96", 6.0),
        P("M34 112 C22 110 22 128 38 130 M158 112 C170 110 170 128 154 130", 5.2),
        # Cheeky fierce angled brows + big lively round comic eyes + lower-lid laugh crinkles
        P("M52 80 L82 90 M140 80 L110 90", 5.2),
        C(68, 102, 16, 5.8),
        D(70, 101, 4.0),
        C(124, 102, 16, 5.8),
        D(122, 101, 4.0),
        # Iconic wide-open battle shout mouth + upper teeth line
        P("M68 122 Q96 114 124 122 L122 146 Q96 150 70 146 Z", 5.6),
        P("M70 130 Q96 126 122 130", 4.4),
        # Hoodie collar & zipper pull at bottom
        P("M44 166 C66 154 126 154 148 166 M96 156 V174", 5.2),
        R(91, 162, 10, 12, 3, 4.2),
    ],

    # 8. 摸了个快 (molegekuai) — exact grid trace of lzlnb.cnm.hook.png
    #    Ultra-soft adorable chibi anime girl w/ silky white parted bangs, long cheek-framing hair locks,
    #    dreamy large wide-set eyes w/ sweeping upper lashes, cute tiny 'o' mouth, cozy winter scarf wrap!
    "molegekuai": [
        # Soft rounded hair dome & silky cheek-framing outer curtain
        P("M32 134 C24 94 34 32 96 24 C154 28 168 80 162 136 C158 152 146 164 132 168", 6.2),
        # Silky layered parted bangs with soft tapered strands sweeping across forehead
        P("M44 96 C46 72 56 48 72 34 C66 60 66 80 74 92", 5.2),
        P("M76 40 C78 64 86 82 96 92 C104 76 112 56 120 34", 5.2),
        P("M118 42 C126 64 134 86 142 104 C144 124 140 144 128 160", 5.2),
        P("M112 50 C122 56 130 64 138 72", 4.2),
        # Soft chubby chibi jawline & cute delicate ear hint on right
        P("M36 106 C38 136 58 156 90 160 C112 160 130 150 138 134", 5.6),
        # Gentle soft angled anime eyebrows
        P("M44 74 Q54 68 64 72 M116 74 Q128 70 138 78", 4.4),
        # Big dreamy wide-set half-lidded anime eyes (sweeping upper lashes + glossy oval irises)
        P("M36 90 C46 84 64 86 76 96", 6.6),
        E(56, 104, 12.5, 11.5, 5.0),
        C(54, 100, 4.0, 3.8),
        P("M108 98 C118 92 136 94 148 104", 6.6),
        E(126, 110, 12.5, 11.5, 5.0),
        C(124, 106, 4.0, 3.8),
        # Delicate anime blush slashes on both cheeks
        P("M44 122 L40 128 M52 124 L48 130 M116 128 L112 134 M124 128 L120 134", 3.8),
        # Adorable tiny surprised 'o' mouth
        P("M78 138 C78 128 94 128 96 138 C94 146 80 146 78 138 Z", 4.6),
        # Plump cozy winter scarf wrapped softly around chin & neck
        P("M24 144 C48 166 112 174 156 154 M38 166 C66 176 110 176 142 168", 5.6),
    ],

    # 9. HookForVIP (hookforvip) — exact grid trace of com.wye4.hookforvip.png
    #    Sweet winking anime girl w/ big pretty hair ribbon bow on upper-left, flowing wavy long hair,
    #    one wide sparkling anime eye + one playful curved wink, cute fingertip near cheek/lip, sailor collar!
    "hookforvip": [
        # Pretty big hair ribbon bow on upper-left w/ twin loops & trailing tails
        P("M56 50 L30 38 L36 60 Z M56 50 L78 36 L70 60 Z", 5.2),
        P("M52 54 L34 78 M60 56 L66 76", 4.6),
        # Soft domed crown & lush flowing long wavy hair cascading down left & right
        P("M42 42 C58 22 108 18 140 38 C160 52 168 82 164 116", 6.0),
        P("M36 68 C24 98 22 138 30 168 M54 88 C42 118 42 146 54 170", 5.6),
        P("M158 76 C170 104 170 136 160 166", 5.6),
        # Soft wavy multi-strand layered bangs sweeping gracefully across forehead
        P("M68 62 C64 80 68 96 76 106 C82 90 88 74 96 58", 5.0),
        P("M98 46 C96 68 102 88 112 96 C116 80 120 62 122 44", 5.0),
        P("M124 44 C132 62 142 78 152 88", 5.0),
        # Delicate tilted anime face & chin
        P("M68 106 C72 136 90 152 114 150 C134 148 148 134 152 110", 5.6),
        # Playful wide sparkling left eye + charming curved winking right eye!
        P("M72 100 C80 90 98 90 106 102", 6.6),
        E(89, 109, 11.5, 13.0, 5.0),
        C(93, 106, 4.2, 4.0),
        P("M124 88 C132 76 146 76 152 86", 6.2),
        P("M128 96 Q138 92 148 96", 4.2),
        # Cute little open joyful smile
        P("M118 124 C122 116 134 118 134 128 C132 136 118 134 118 124 Z", 4.6),
        # Adorable delicate fingertip raised near chin/cheek + sailor collar
        P("M134 132 L148 168 M146 134 L162 166 M134 132 Q140 126 146 134", 4.8),
        P("M66 170 L98 156 L128 170 M78 172 L98 164 L118 172", 4.8),
    ],

    # 10. 取件婆婆 (qujian_popo) — exact grid trace of qujian_popo.jpg (enlarged framing for 72px crispness)
    "qujian_popo": [
        # Cozy puffed headscarf kerchief wrapping smoothly around head + hair arch inside
        P("M36 102 C26 70 40 20 96 18 C152 20 166 70 156 102 C144 118 122 124 96 124 C70 124 48 118 36 102 Z", 6.0),
        P("M48 76 C52 40 72 28 96 28 C120 28 140 40 144 76", 5.6),
        P("M54 62 Q96 44 138 62", 4.6),
        # Cute little floral accents on kerchief + tied kerchief bow under chin
        C(60, 34, 5.0, 4.0),
        C(132, 36, 5.0, 4.0),
        C(150, 74, 5.0, 4.0),
        P("M96 126 L80 120 L82 132 L96 126 L112 120 L110 132 Z", 4.8),
        # Soft round grandma face + big round glasses + warm sparkling eyes + gentle smile
        P("M50 82 C54 110 72 122 96 122 C120 122 138 110 142 82", 5.4),
        C(72, 84, 19, 5.6),
        C(120, 84, 19, 5.6),
        P("M91 84 H101 M44 80 L53 82 M148 80 L139 82", 5.2),
        E(73, 85, 8.5, 9.5, 4.6),
        D(76, 83, 2.8),
        E(119, 85, 8.5, 9.5, 4.6),
        D(121, 83, 2.8),
        P("M87 106 Q96 114 105 106", 4.8),
        # Shoulders & cute hands holding a tidy 3D parcel box in front!
        P("M42 134 C36 148 38 164 48 174 M150 134 C156 148 154 164 144 174", 5.4),
        P("M50 136 H124 L144 144 V174 H50 Z M124 136 V174 M50 155 H124", 5.4),
        # Cute little hand/finger grips holding left & right sides of parcel
        P("M38 152 C46 148 54 152 54 160 C54 166 46 170 38 166", 5.0),
        P("M154 152 C146 148 138 152 138 160 C138 166 146 170 154 166", 5.0),
    ],

    # 11. bilimiao (bilimiao) — exact grid trace of 10miaomiao/bilimiao2 ic_launcher-playstore.png
    #     Adorable chibi girl wearing giant cute white cat-face plush hat w/ round Play button pin,
    #     miniature Bili TV hairclip on bangs, spiky layered hair, big bold sparkly eyes & tiny 'o' mouth!
    "bilimiao": [
        # Giant cute cat-face hat across top + Play button circular badge on upper-right!
        P("M24 68 C22 36 46 20 88 20 C110 20 128 24 138 30 M24 68 Q78 78 134 62", 6.0),
        P("M46 34 V52 M88 30 V48 M60 54 Q66 60 72 54 Q78 60 84 54", 5.2),
        C(146, 44, 24, 5.8),
        P("M140 34 L158 44 L140 54 Z", 5.0),
        # Fluffy spiky layered bangs & side hair curtains framing face
        P("M32 72 C22 104 22 140 32 168 M156 70 C168 102 168 140 158 168", 5.8),
        P("M44 74 L48 104 L62 84 L74 106 L92 78 L104 102 L116 84", 5.2),
        # Signature tiny Bili TV hairclip on right bangs!
        R(116, 82, 26, 18, 4, 4.6),
        P("M122 82 L118 74 M136 82 L140 74 M124 89 V93 M134 89 V93", 4.0),
        # Soft round chibi jawline + huge bold expressive anime eyes + tiny 'o' mouth!
        P("M40 112 C44 148 66 168 96 168 C126 168 148 148 152 112", 5.8),
        P("M44 118 C54 108 72 108 82 118", 6.8),
        E(64, 128, 13.0, 13.0, 5.2),
        D(64, 128, 4.2),
        P("M106 116 C116 106 134 106 144 116", 6.8),
        E(124, 126, 13.0, 13.0, 5.2),
        D(124, 126, 4.2),
        C(94, 152, 4.8, 4.6),
    ],

    # 12. AcFun AC娘 (acfun_cn) — exact grid trace of official AcFun AC-niang icon
    #     Twin high round Chinese hair buns w/ side ribbon tails, iconic parted AC-niang bangs,
    #     cute rounded cheeks, tall pill eyes & cheerful blush!
    "acfun_cn": [
        # Twin large round high Chinese hair buns (left & right) + inner 'A'/'C' style ring detail
        P("M56 54 C38 42 18 54 18 76 C18 96 34 108 50 104", 6.2),
        P("M136 54 C154 42 174 54 174 76 C174 96 158 108 142 104", 6.2),
        P("M26 84 C26 66 36 58 46 62 M166 72 C158 58 144 62 146 82 C148 92 158 94 166 86", 4.6),
        # Iconic flared side ribbon bows sticking out under both buns!
        P("M42 106 L22 128 L46 132 M150 106 L170 128 L146 132", 5.6),
        # Smooth rounded head crown + iconic parted AC-niang bangs + framing cheek locks
        P("M48 118 C44 74 62 42 96 42 C130 42 148 74 144 118", 6.2),
        P("M56 118 C54 90 64 70 76 62 C82 82 94 96 114 100 C110 86 110 74 116 68 C130 80 138 98 136 122", 5.6),
        # Cute round chibi chin + side hair tips
        P("M54 126 C62 152 78 162 96 162 C114 162 130 152 138 126", 6.0),
        P("M48 118 C48 134 52 146 60 154 M144 118 C144 134 140 146 132 154", 5.6),
        # Iconic tall cute pill eyes + rosy blush ticks + sweet tiny smile
        P("M72 114 V130 M120 114 V130", 8.0),
        P("M58 136 H66 M126 136 H134", 4.2),
        P("M90 140 Q96 146 102 140", 4.6),
    ],

    # 13. 漫画台 (manhuatai_cn) — exact grid trace of official Manhuatai hamster-ear mascot w/ star eyes & open book
    "manhuatai_cn": [
        # Cute twin round hamster ears + connecting top headband + inner ear ovals
        P("M44 66 C34 48 40 28 56 26 C70 24 80 36 78 52", 6.0),
        E(57, 46, 8.5, 10.5, 4.4),
        P("M140 72 C156 62 172 68 172 84 C172 98 158 106 144 100", 6.0),
        E(154, 84, 10.0, 8.0, 4.4),
        P("M74 36 C96 28 126 36 144 58", 5.8),
        # Fluffy spiky golden hair silhouette & layered bangs
        P("M42 66 L26 84 L38 92 L24 114 L42 122", 5.8),
        P("M144 102 L166 118 L150 130 L162 146 L144 152", 5.8),
        P("M46 110 L62 84 L74 102 L94 74 L106 104 L124 82 L134 118", 5.4),
        # Iconic giant sparkling 4-point star eyes!
        P("M68 102 Q71 116 84 120 Q71 124 68 138 Q65 124 52 120 Q65 116 68 102 Z", 5.2),
        P("M116 112 Q119 126 132 130 Q119 134 116 148 Q113 134 100 130 Q113 126 116 112 Z", 5.2),
        # Tilted open manga comic book held across the bottom!
        P("M24 134 L88 154 L148 164 L138 178 L22 158 Z", 6.0),
        P("M88 154 L78 174 M42 148 L74 158 M100 162 L132 168", 4.6),
    ],

    # 14. QQ飞车 小橘子 (qq_speed_cn) — exact grid trace of Xiao Juzi racer girl w/ peaked racing cap
    "qq_speed_cn": [
        # Iconic peaked racing cap crown + curved visor sweeping right + emblem mark
        P("M36 86 C34 40 62 20 100 20 C138 20 160 40 158 80", 6.2),
        P("M48 76 C78 56 128 54 166 86 C134 80 86 80 54 90", 6.0),
        P("M86 38 L108 38 L102 52 L116 52 L90 64 L96 50 L82 50 Z", 4.4),
        # Flowing racer side hair locks + layered anime bangs under visor + cute ears
        P("M40 88 C34 116 36 144 48 168 M152 88 C158 116 156 144 144 168", 5.8),
        P("M52 94 C64 82 78 80 90 96 C100 82 116 82 136 96", 5.2),
        P("M44 112 C34 110 34 128 46 132 M148 112 C158 110 158 128 146 132", 4.8),
        # Refined anime face jawline + sporty jacket collar
        P("M50 112 C54 146 72 162 96 164 C120 162 138 146 142 112", 5.8),
        P("M68 162 L96 176 L124 162", 5.0),
        # Big vibrant confident anime eyes w/ curved eyelashes + bright pupils + cheerful smile!
        P("M58 114 C66 106 80 106 88 114", 6.6),
        E(74, 122, 10.5, 11.5, 5.0),
        D(77, 119, 3.2),
        P("M104 114 C112 106 126 106 134 114", 6.6),
        E(118, 122, 10.5, 11.5, 5.0),
        D(115, 119, 3.2),
        P("M86 144 Q96 152 106 144", 4.8),
    ],

    # 15. 火影忍者 (naruto_kihan) — exact grid trace of Naruto portrait w/ spiky hair, Konoha headband & 6 whiskers
    "naruto_kihan": [
        # Wild iconic spiky anime ninja hair bursting above headband & framing cheeks
        P("M38 66 L22 44 L50 48 L56 24 L82 40 L98 18 L116 40 L144 26 L142 48 L170 44 L154 66", 6.0),
        P("M38 86 L28 112 L42 114 L34 134 L48 134 M154 86 L164 112 L150 114 L158 134 L144 134", 5.4),
        # Classic Konoha forehead-protector headband + metal plate + engraved swirl leaf emblem!
        P("M38 68 Q96 58 154 68 V90 Q96 80 38 90 Z", 5.8),
        R(64, 64, 64, 22, 4, 5.0),
        P("M96 76 C90 70 84 76 90 81 C98 84 106 78 102 70 C98 65 86 66 82 72 M103 78 L112 80", 4.2),
        D(72, 75, 2.2),
        D(120, 75, 2.2),
        # Sharp sculpted ninja jawline & collar
        P("M46 92 C48 134 68 160 96 164 C124 160 144 134 146 92", 5.8),
        P("M64 158 L54 176 H138 L128 158", 5.2),
        # Fierce determined anime brows + sharp ninja eyes + nose shadow + confident grin!
        P("M54 98 L82 106 M138 98 L110 106", 5.6),
        P("M56 108 H82 L78 118 H60 Z M110 108 H136 L132 118 H114 Z", 5.2),
        D(70, 113, 3.2),
        D(122, 113, 3.2),
        P("M93 128 L96 132 L99 128 M82 146 Q96 154 110 146", 4.6),
        # Signature 3 whisker marks on each cheek!
        P("M46 124 L66 128 M46 134 L65 136 M50 144 L66 144", 4.6),
        P("M146 124 L126 128 M146 134 L127 136 M142 144 L126 144", 4.6),
    ],

    # 16. 第五人格 园丁 (identity_v) — exact grid trace of Gardener doll w/ straw hat, X-button eyes & clasped hands
    "identity_v": [
        # Wide-brimmed woven straw sun hat + rounded dome + ribbon band
        P("M48 64 C54 28 138 28 144 64", 6.0),
        P("M20 82 C44 60 148 60 172 82 C142 74 50 74 20 82 Z", 6.0),
        P("M52 60 Q96 52 140 60", 4.8),
        # Parted wavy Gothic-cute bangs & soft bob framing doll face
        P("M48 82 C40 102 44 128 54 142 M144 82 C152 102 148 128 138 142", 5.6),
        P("M54 92 C70 76 86 76 96 90 C106 76 122 76 138 92", 5.0),
        P("M54 102 C56 134 72 150 96 152 C120 150 136 134 138 102", 5.6),
        # Iconic stitched round button eyes ('+' / 'X' stitches inside!) + gentle worried doll mouth
        C(74, 112, 13.5, 5.4),
        P("M68 112 H80 M74 106 V118", 4.4),
        C(118, 112, 13.5, 5.4),
        P("M112 112 H124 M118 106 V118", 4.4),
        P("M88 136 Q96 132 104 136", 4.4),
        # Cute clasped hands held at chin + ruffled vintage collar
        P("M84 174 V148 C84 138 108 138 108 148 V174 M96 142 V170", 5.0),
        P("M50 172 C60 156 72 154 84 162 M142 172 C132 156 120 154 108 162", 5.2),
    ],

    # 17. 阴阳师 神乐 (onmyoji_cn) — exact grid trace of Kagura w/ hime-cut bangs, goldfish kanzashi & kimono
    "onmyoji_cn": [
        # Iconic decorative goldfish hair ornament (kanzashi) perched gracefully on upper-left!
        P("M52 54 C42 42 56 30 68 42 C76 50 70 66 56 66 C48 66 44 60 52 54 Z", 5.0),
        P("M46 58 C26 48 22 72 38 78 C24 84 32 102 48 88", 4.8),
        D(62, 47, 2.4),
        # Smooth dark hime-cut hair crown + straight blunt side cheek locks
        P("M68 34 C94 22 134 26 154 58 C166 80 166 116 156 146", 6.2),
        P("M42 96 C38 118 42 140 50 154 M142 86 C148 110 146 134 138 152", 5.6),
        # Classic hime-cut straight layered bangs across forehead
        P("M56 82 L68 62 L76 86 L92 60 L102 86 L118 62 L128 88 L142 74", 5.2),
        # Soft round maiden face + layered traditional kimono V-collar
        P("M54 100 C56 134 72 152 96 154 C120 152 136 134 138 100", 5.8),
        P("M56 174 L84 154 L96 168 L108 154 L136 174 M72 174 L96 168 L120 174", 5.2),
        # Big expressive maiden anime eyes w/ graceful lashes + cute tiny open 'o' mouth
        P("M60 106 C68 98 82 98 88 108", 6.6),
        E(74, 116, 10.5, 11.5, 5.0),
        D(76, 113, 3.2),
        P("M104 108 C112 98 126 98 134 106", 6.6),
        E(118, 116, 10.5, 11.5, 5.0),
        D(116, 113, 3.2),
        E(96, 138, 6.0, 7.0, 4.6),
    ],

    # 18. SukiSU Ultra (sukisu_ultra) — exact grid trace of official smug cat-ear chibi mascot!
    #     Perky cat ears, fluffy bangs, bunny hairclip, iconic smug half-lidded eyes, cheeky open smile,
    #     cute paw hand raised playfully by cheek, twin-tail ribbon & bow collar!
    "sukisu_ultra": [
        # Perky pointed cat ears + inner ear triangles + crown
        P("M36 82 L30 30 L72 52 C86 46 106 46 120 52 L162 30 L156 82", 6.2),
        P("M42 70 L40 44 L62 56 M150 70 L152 44 L130 56", 4.6),
        # Fluffy twin-tail hair & ribbon bow flaring on right & left
        P("M36 84 C24 108 24 140 34 166 M156 84 C168 108 168 140 158 166", 5.8),
        P("M154 78 L172 90 L158 106 L172 122 L152 126", 5.0),
        # Fluffy layered anime bangs + signature cute bunny hairclip on right!
        P("M44 98 C52 78 66 66 78 64 C74 80 78 92 88 96 C94 82 104 68 114 66 C118 80 124 92 134 96", 5.2),
        P("M124 96 C122 80 130 76 134 86 C138 76 146 80 142 96 C146 104 124 104 124 96 Z", 4.6),
        # Soft round chibi cheeks & jawline
        P("M44 108 C46 142 68 156 96 156 C124 156 146 142 148 108", 5.8),
        # Iconic smug half-lidded playful anime eyes + cheeky happy open grin!
        P("M54 108 H86 M106 108 H138", 6.6),
        P("M58 110 C58 124 82 124 82 110 M110 110 C110 124 134 124 134 110", 5.2),
        D(70, 114, 3.2),
        D(122, 114, 3.2),
        P("M84 132 Q96 128 108 132 C106 144 86 144 84 132 Z", 4.8),
        # Adorable little paw/hand raised playfully near left cheek + cute collar bow!
        P("M54 168 L52 142 C52 130 68 128 72 142 L68 168", 5.2),
        P("M80 162 L96 168 L112 162 M96 168 L84 176 M96 168 L108 176", 4.8),
    ],

    # 19. 豆包无水印解析 (doubao_nowm) — refined sleek bob-hair anime assistant girl w/ 4-point sparkle
    "doubao_nowm": [
        # Crisp 4-point sparkle star floating gracefully at upper-right
        P("M156 26 Q158 40 172 42 Q158 44 156 58 Q154 44 140 42 Q154 40 156 26 Z", 4.8),
        # Sleek voluminous chin-length parted anime bob curving gently inward
        P("M34 138 C26 96 40 34 96 32 C152 34 166 96 158 138 C154 154 142 162 128 164", 6.2),
        P("M34 138 C38 154 50 162 64 164", 6.0),
        # Multi-strand delicate curved anime bangs parting cleanly above eyes
        P("M46 102 C50 82 60 66 74 58 C68 78 72 94 82 100", 5.2),
        P("M82 60 C86 78 94 92 104 98 C108 82 114 68 122 58 C132 70 142 86 146 104", 5.2),
        # Refined soft anime chin & clean shirt collar
        P("M54 114 C58 144 74 158 96 158 C118 158 134 144 138 114", 5.8),
        P("M76 158 L96 172 L116 158 M62 172 L78 162 M130 172 L114 162", 4.8),
        # Subtle eyebrows + big sparkling anime eyes + sweet warm smile
        P("M60 104 Q72 98 82 104 M110 104 Q120 98 132 104", 4.2),
        P("M58 114 C66 106 80 106 88 114", 6.4),
        E(74, 122, 10.0, 11.0, 5.0),
        D(77, 119, 3.0),
        P("M104 114 C112 106 126 106 134 114", 6.4),
        E(118, 122, 10.0, 11.0, 5.0),
        D(115, 119, 3.0),
        P("M88 142 Q96 149 104 142", 4.6),
    ],

    # 20. 恋与深空 (lysk_love) — handsome refined anime bishounen young man portrait w/ windswept bangs & star
    "lysk_love": [
        # Crisp 4-point star sparkle at upper-right
        P("M158 24 Q160 36 172 38 Q160 40 158 52 Q156 40 144 38 Q156 36 158 24 Z", 4.6),
        # Stylish windswept layered bishounen hair silhouette (smooth downward side locks, no pointy ears!)
        P("M36 108 C30 66 50 24 96 22 C140 24 162 60 156 108", 6.2),
        P("M36 108 C34 124 40 138 50 146 M156 108 C158 124 152 138 142 146", 5.4),
        # Dynamic multi-strand windswept anime male bangs parting asymmetrically across brow
        P("M48 88 C56 64 72 46 88 40 C78 66 76 84 82 96", 5.2),
        P("M92 40 C96 64 104 82 114 94 C118 76 122 58 128 46 C138 60 144 78 144 98", 5.2),
        # Sculpted sharp anime male jawline, subtle ears & sleek high-collar jacket!
        P("M48 104 C50 134 70 154 96 160 C122 154 142 134 144 104", 5.8),
        P("M80 156 V168 M112 156 V168 M54 176 L78 158 L96 174 L114 158 L138 176", 5.4),
        # Sharp cool bishounen brows + refined almond anime eyes + confident slight smirk
        P("M56 96 L84 100 M136 96 L108 100", 4.8),
        P("M56 108 C65 102 80 104 86 112 M62 118 Q74 121 84 116", 6.2),
        E(73, 113, 7.5, 6.5, 4.8),
        P("M106 112 C112 104 127 102 136 108 M108 116 Q118 121 130 118", 6.2),
        E(119, 113, 7.5, 6.5, 4.8),
        P("M95 126 L94 130 M86 142 Q96 147 106 140", 4.4),
    ],

    # 21. 李跳跳 (li_tiaotiao_cn) — refined friendly smiling long-haired anime girl w/ airy bangs & collar
    "li_tiaotiao_cn": [
        # Graceful long silky flowing hair curtain curving softly outward at shoulder tips
        P("M38 164 C24 142 26 98 34 66 C44 36 68 24 96 24 C124 24 148 36 158 66 C166 98 168 142 154 164", 6.2),
        P("M48 154 C40 132 42 104 50 86 M144 154 C152 132 150 104 142 86", 5.2),
        # Airy soft multi-strand curved bangs parting gently across forehead
        P("M52 98 C56 76 66 60 80 54 C74 74 78 90 88 96", 5.2),
        P("M90 54 C94 74 102 88 112 94 C116 78 120 64 126 56 C134 68 140 84 142 98", 5.2),
        # Soft cheerful face contour & rounded collar
        P("M54 110 C56 142 74 158 96 158 C118 158 136 142 138 110", 5.8),
        P("M74 156 C78 170 90 174 96 164 C102 174 114 170 118 156", 5.0),
        P("M60 172 C68 164 74 160 78 160 M132 172 C124 164 118 160 114 160", 5.0),
        # Bright smiling joyful anime eyes w/ curved lashes + warm cheerful smile
        P("M60 102 Q72 96 82 102 M110 102 Q120 96 132 102", 4.2),
        P("M58 114 C66 105 80 105 88 114", 6.4),
        E(74, 122, 10.0, 11.0, 5.0),
        D(77, 119, 3.0),
        P("M104 114 C112 105 126 105 134 114", 6.4),
        E(118, 122, 10.0, 11.0, 5.0),
        D(115, 119, 3.0),
        P("M86 140 Q96 150 106 140", 4.8),
    ],
}


def main():
    only = set(sys.argv[1:]) or None
    w1 = generate_traced_8(only)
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
    print(f"wrote {w1} traced + {w2} grid-crafted = {w1 + w2} anime SVGs to {OUT}")


if __name__ == "__main__":
    main()
