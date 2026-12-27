"""Adopted bold-abstracted anime & character icons (8 icons: yuanmeng_gfx, zhisheng_weather,
bilipai, jmcomicx, xiaodou_ai, bilimiao, gogh, laqoo).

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


def generate_bold_traced_2(only=None):
    """Bold smooth evenodd vector trace for adopted gogh and laqoo (when NI_CONCEPT_DIR is set)."""
    if ART is None or not (ART / "concept_sheet_a_1797522597789.jpg").exists():
        return 0
    sa = Image.open(ART / "concept_sheet_a_1797522597789.jpg")
    wa, ha = sa.size
    specs = [
        ("gogh", sa.crop((0, 0, wa // 2, ha // 2)), 166.0, 3),
        ("laqoo", sa.crop((0, ha // 2, wa // 2, ha)), 166.0, 3),
    ]
    wrote = 0
    for name, crop, tbox, dil in specs:
        if only and name not in only:
            continue
        svg = _raster_cell_to_svg(crop, target_box=tbox, dilate_px=dil)
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        wrote += 1
    return wrote


I = {
    # 1. 鸢梦画质助手 (yuanmeng_gfx)
    "yuanmeng_gfx": [
        P("M32 82 C24 60 24 34 30 22 C44 26 62 36 74 48", 7.4),
        P("M160 82 C168 60 168 34 162 22 C148 26 130 36 118 48", 7.4),
        P("M80 44 C72 24 94 12 116 18", 6.8),
        P("M68 48 C84 40 108 40 124 48", 7.2),
        P("M32 84 C20 102 22 120 32 128 C20 140 24 160 40 168 C50 172 60 168 66 160", 7.2),
        P("M160 84 C172 102 170 120 160 128 C172 140 168 160 152 168 C142 172 132 168 126 160", 7.2),
        P("M42 106 C48 88 60 76 74 72 C68 86 68 98 76 106", 6.2),
        P("M74 72 C84 86 92 102 96 110 C100 98 106 84 114 74 C124 82 132 94 136 106", 6.2),
        P("M126 70 C140 76 150 92 152 106", 6.2),
        P("M46 124 C48 150 68 164 96 164 C124 164 144 150 146 124", 7.0),
        P("M76 164 L96 176 L116 164", 6.4),
        C(68, 128, 21, 6.8),
        C(124, 128, 21, 6.8),
        P("M89 126 Q96 122 103 126", 6.4),
        E(69, 129, 8.5, 9.5, 6.2),
        E(123, 129, 8.5, 9.5, 6.2),
        P("M90 148 Q96 154 102 148", 6.0),
    ],

    # 2. 枳生天气 (zhisheng_weather)
    "zhisheng_weather": [
        P("M34 164 C24 136 26 94 34 64 C44 36 68 26 94 26 C108 26 120 30 130 38", 7.6),
        P("M156 80 C166 108 166 140 156 164", 7.6),
        P("M46 100 C50 76 62 60 76 54 C70 74 74 90 84 96", 6.4),
        P("M86 54 C90 74 98 88 108 94 C112 78 118 66 124 58 C134 72 142 86 144 102", 6.4),
        P("M52 114 C56 144 74 160 96 160 C118 160 136 144 140 114", 7.4),
        P("M74 160 L96 174 L118 160", 6.6),
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 8.5, 9.5, 6.4),
        E(118, 124, 8.5, 9.5, 6.4),
        P("M89 146 Q96 152 103 146", 6.2),
        P("M124 72 H158 C166 72 170 65 168 58 C166 52 160 50 154 51 C150 40 134 40 130 51 C121 52 117 60 119 67 C120 70 122 72 124 72 Z", 6.8),
        P("M148 39 C154 28 168 30 170 43", 6.2),
    ],

    # 3. BiliPai (bilipai)
    "bilipai": [
        P("M42 74 C38 60 44 48 56 44 C60 32 72 26 84 28 C92 22 106 22 114 28 C126 26 138 32 142 44 C154 48 160 60 156 74", 7.0),
        P("M52 74 C56 44 74 34 99 34 C124 34 142 44 146 74", 6.8),
        P("M46 76 L26 68 L22 86 L44 86 M32 88 L20 116", 6.4),
        P("M148 86 L168 82 L170 98 L150 98 M158 100 L166 126", 6.4),
        P("M46 90 C34 118 26 148 22 174 M144 92 C156 120 164 150 168 174", 7.2),
        P("M60 76 C56 88 58 98 64 104", 6.2),
        P("M68 68 C66 84 70 96 78 102 C80 90 84 78 90 68", 6.2),
        P("M92 64 C90 82 94 96 102 102 C106 90 112 78 118 68", 6.2),
        P("M122 72 C122 86 126 98 132 106", 6.2),
        P("M56 106 C58 134 72 154 96 156 C120 154 134 134 136 106", 7.0),
        P("M61 114 C68 106 82 106 89 114 M105 114 C113 106 126 106 133 114", 7.4),
        E(75, 123, 8.5, 9.5, 6.2),
        E(119, 123, 8.5, 9.5, 6.2),
        P("M89 142 Q96 148 103 142", 6.0),
        P("M72 156 Q96 168 122 156 M96 164 L82 174 M96 164 L110 174", 6.2),
    ],

    # 4. JMComicX (jmcomicx)
    "jmcomicx": [
        P("M42 98 C38 52 60 30 96 30 C122 30 140 40 148 60", 7.6),
        P("M42 92 C22 110 22 142 34 166 M150 92 C170 110 170 142 158 166", 7.4),
        P("M50 98 C54 74 64 58 78 52 C72 72 76 88 86 94", 6.4),
        P("M88 52 C92 72 100 86 110 92 C114 76 120 62 126 54 C134 68 140 84 142 98", 6.4),
        P("M52 114 C56 146 74 162 96 162 C118 162 136 146 140 114", 7.4),
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 8.5, 9.5, 6.4),
        E(118, 124, 8.5, 9.5, 6.4),
        P("M86 144 H106 C104 156 88 156 86 144 Z", 6.2),
        P("M130 62 C130 44 156 44 158 60 C158 72 138 74 130 66 M158 60 L170 50", 6.8),
    ],

    # 6. 小豆 (xiaodou_ai)
    "xiaodou_ai": [
        P("M132 24 L128 42 M152 30 L144 46 M168 48 L154 58", 7.4),
        P("M28 164 C22 102 44 48 96 48 C148 48 170 102 164 164", 7.6),
        P("M42 164 C38 128 48 92 66 80 C80 90 96 90 112 74 C124 90 140 98 150 90 C156 112 158 140 152 164", 6.8),
        P("M54 132 C64 152 80 160 96 160 C112 160 128 152 138 132", 7.2),
        P("M76 160 L96 174 L116 160", 6.6),
        P("M58 114 C66 105 80 105 88 114 M104 114 C112 105 126 105 134 114", 7.4),
        E(74, 124, 9.0, 10.0, 6.4),
        E(120, 124, 9.0, 10.0, 6.4),
        P("M88 145 Q96 152 104 145", 6.4),
    ],

    # 11. bilimiao (bilimiao)
    "bilimiao": [
        P("M34 72 C32 38 58 22 94 22 C106 22 118 24 126 28 M34 72 Q82 80 132 66", 7.6),
        P("M56 42 V54 M88 42 V54", 6.8),
        C(146, 46, 24, 7.4),
        P("M140 36 L158 46 L140 56 Z", 6.6),
        P("M36 76 C26 108 26 142 36 168 M154 74 C164 106 164 142 154 168", 7.6),
        P("M48 98 L58 76 L68 98 L84 74 L98 98 L114 76 L126 98 L142 82", 6.4),
        P("M50 120 C56 150 74 164 96 164 C118 164 136 150 142 120", 7.4),
        P("M58 112 C66 104 80 104 88 112 M104 112 C112 104 126 104 134 112", 7.4),
        E(74, 123, 8.5, 9.5, 6.4),
        E(118, 123, 8.5, 9.5, 6.4),
        P("M84 146 Q90 153 96 146 Q102 153 108 146", 6.4),
    ],
}


def main():
    only = set(sys.argv[1:]) or None
    w1 = generate_bold_traced_2(only)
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
    print(f"wrote {w1} bold-traced + {w2} vector = {w1 + w2} adopted anime SVGs to {OUT}")


if __name__ == "__main__":
    main()
