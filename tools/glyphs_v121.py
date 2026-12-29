"""v1.2.1 custom glyphs: GitHub Issue #17 (21 new icons, 192x192 Notion line style).

Run: python tools/glyphs_v121.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from glyph_prims import P, C, E, D, R, G, T, K, GR  # noqa: F401

OUT = Path(__file__).resolve().parent.parent / "custom"

I = {
    # 1. 八门神器 (com.zhangkongapp.joke.bamenshenqi): bold diagonal key + mini wrench at bottom-right
    "bamen_shenqi": [
        # Key circular head top-right + keyhole
        C(122, 68, 30, 10.5),
        C(122, 68, 10, 8.5),
        # Diagonal key shaft & teeth sloping down-left
        P("M100 90 L38 152 L54 156 L68 142 M58 132 L70 144 M74 116 L86 128", 10.5),
        # Small repair wrench tucked at bottom-right
        P("M122 128 L150 156", 9.5),
        P("M124 114 C114 110 106 118 110 128 C114 134 122 134 126 128", 8.5),
    ],

    # 2. 斌哥游戏宝盒 (com.yf.yuji.bgyxbh): open treasure game box w/ flaps, gamepad front & peeking star card
    "binge_gamebox": [
        # Main cardboard box front
        P("M44 86 H148 V148 C148 154 142 158 136 158 H56 C50 158 44 154 44 148 Z", 10),
        # Open flared top flaps
        P("M44 86 L26 68 L74 64 L96 86", 9.5),
        P("M148 86 L166 68 L118 64 L96 86", 9.5),
        # Gamepad emblem centered on box front
        P("M72 114 H120 C128 114 132 122 130 132 C128 138 122 140 116 136 L110 132 H82 L76 136 C70 140 64 138 62 132 C60 122 64 114 72 114 Z", 8),
        P("M74 122 H84 M79 117 V127", 6.5),
        D(114, 121, 3.5),
        D(120, 126, 3.5),
        # Game card + lucky sparkle peeking out of open box
        P("M76 62 L84 36 L118 44 L112 64", 9),
        D(98, 52, 4.5),
    ],

    # 3. 老木游戏社区 (myapp.laomushequ): cheerful game community — gamepad crowned w/ sprouting tree (木)
    "laomu_game": [
        # Sprouting tree / stylized 木 rising cleanly above gamepad
        P("M96 96 V42", 10),
        P("M96 64 C76 62 66 48 68 34 C84 34 94 46 96 64 Z", 9),
        P("M96 68 C116 66 128 52 126 38 C110 38 98 50 96 68 Z", 9),
        # Chunky handheld gamepad below
        P(
            "M48 98 H144 C156 98 164 108 162 124 L158 144 C156 154 146 158 138 150 "
            "L122 136 H70 L54 150 C46 158 36 154 34 144 L30 124 C28 108 36 98 48 98 Z",
            10,
        ),
        # D-pad left + twin action dots right
        P("M52 118 H72 M62 108 V128", 8.5),
        D(126, 114, 5.5),
        D(138, 124, 5.5),
    ],

    # 4. 联通智家 (com.woapp.hebei): rounded smart-home house outline enclosing China Unicom endless knot
    "wohome_unicom": [
        # Signature rounded house roof & walls
        P(
            "M96 32 L156 80 C162 85 162 94 155 98 L146 102 V142 "
            "C146 152 138 158 128 158 H64 C54 158 46 152 46 142 V102 "
            "L37 98 C30 94 30 85 36 80 Z",
            10.5,
        ),
        # Clean China Unicom 4-loop interlocking endless knot centered at (96, 108)
        GR(45, 96, 108, R(64, 94, 64, 28, 14, 8.5)),
        GR(-45, 96, 108, R(64, 94, 64, 28, 14, 8.5)),
    ],

    # 5. 轻小说文库 (org.mewx.wenku8_flutter): clean simplified 3/4 side-profile matching official Wenku8 silhouette
    "wenku8_flutter": [
        # Crown sweeping from outer-left airy wisp around top to bookmark hairclip
        P("M28 112 C22 86 36 52 62 32 C84 16 116 18 136 38 C142 44 146 50 148 56", 7.2),
        # Second outer-left hair lock sweeping down & curling softly inward
        P("M48 140 C32 122 34 94 48 68", 6.8),
        # Inner cheek-framing hair crescent curling gracefully under cheek
        P("M72 146 C50 142 46 118 54 90 C60 72 70 60 78 52", 6.6),
        # Two clean sweeping bangs parting over forehead
        P("M94 64 C90 88 78 104 64 112", 6.4),
        P("M94 64 C104 80 116 90 124 102", 6.4),
        # Right outer hair lock continuing below bookmark clip down to braid
        P("M148 76 C160 86 162 98 154 108", 7.0),
        # Delicate tilted 3/4 cheek & pointed chin
        P("M68 112 C74 128 86 138 98 142 C112 136 124 124 128 108", 6.8),
        # Graceful angled closed eye + cleanly separated delicate brow
        P("M93 111 C100 113 108 111 114 105", 6.8),
        P("M87 95 Q95 92 104 93", 5.5),
        # Cute ear behind right jaw
        P("M126 92 C136 88 144 96 140 108 C137 114 130 116 126 112", 6.2),
        # Iconic notched rectangular bookmark hair clip sitting cleanly on right hair
        P("M124 58 L140 50 L149 72 L139 70 L132 80 Z", 6.2),
        # Clean 3-tier diagonal braided ponytail + notched ribbon tail
        P("M146 100 C156 108 156 120 146 126 C154 134 148 146 134 150 C138 156 134 164 124 166 L112 176 L116 156", 6.8),
        P("M130 116 C122 124 120 134 124 142 C114 146 112 156 118 162", 6.4),
        P("M126 130 L146 126 M122 144 L136 150", 6.0),
    ],

    # 6. 推书君 (com.tsj.pushbook): fresh overlapping twin curved leaves sprouting from a stem
    "tuishujun": [
        # Larger foreground right-sweeping leaf + stem
        P("M52 150 C50 98 84 54 154 44 C152 108 118 146 52 150 Z", 10.5),
        P("M42 158 C72 126 102 98 132 72", 9.5),
        # Smaller background left leaf tucked behind
        P("M62 114 C40 94 34 66 44 38 C72 42 94 60 100 80", 10),
    ],

    # 7. 我爱卡 (com.woaika.kashen): stacked credit cards in wallet pocket w/ chip & twin card circles
    "woaika_cn": [
        # Staggered upper card rims peeking out behind
        P("M44 58 C44 48 52 42 62 42 H130 C140 42 148 48 148 58", 9.5),
        P("M36 74 C36 64 44 58 54 58 H138 C148 58 156 64 156 74", 9.5),
        # Front wallet / card body
        R(32, 74, 128, 82, 18, 10),
        # Signature angled wallet pocket divider seam
        P("M32 108 L86 126 L160 100", 9),
        # Small EMV card chip on upper-left
        R(48, 88, 22, 15, 4, 7.2),
        # Overlapping twin payment circles bottom-right
        C(118, 134, 11.5, 7.8),
        C(134, 134, 11.5, 7.8),
    ],

    # 8. Altare (gg.altare.verify): exact official console.altare.gg/altare-logo.svg interlocking brackets
    "altare_verify": [
        # Upper half-bracket (scaled faithfully from official 1000x1000 SVG)
        P(
            "M34 96 V54 C34 42 42 34 54 34 H138 C150 34 158 42 158 54 V72 "
            "C158 75 156 76 153 76 H91 C86 76 84 80 87 84 L96 96 H34 Z",
            10,
        ),
        # Lower rotationally symmetric half-bracket
        P(
            "M158 96 V138 C158 150 150 158 138 158 H54 C42 158 34 150 34 138 V120 "
            "C34 117 36 116 39 116 H101 C106 116 108 112 105 108 L96 96 H158 Z",
            10,
        ),
    ],

    # 9. APKFx (com.apkfxa.app): bold stylized 分享 + top-right slanted MOD corner ribbon accent
    "apkfx_app": [
        # 分 (x=28..88, y=58..134)
        P("M52 58 L30 92 M66 58 L88 92", 8.8),
        P("M38 92 H80 C80 122 74 134 62 134 H56 M58 92 L36 134", 8.8),
        # 享 (x=102..162, y=58..134)
        P("M132 54 V66 M102 68 H162", 8.5),
        R(112, 80, 40, 18, 4, 7.8),
        P("M110 110 H152 L134 122 V136 L124 134 M102 124 H162", 8.2),
        # Slanted top-right MOD ribbon accent
        P("M126 30 L164 68", 10),
    ],

    # 10. GalNook (com.galnook): open book + clean uncrowded sakura blossom + sparkle + outer orbit
    "galnook": [
        # Open book pages at bottom
        P(
            "M96 152 C78 138 52 134 28 140 L42 110 C64 106 84 114 96 128 "
            "C108 114 128 106 150 110 L164 140 C140 134 114 138 96 152 Z",
            9.5,
        ),
        # 4-point sparkle star upper-left
        P("M58 50 Q60 72 78 74 Q60 76 58 96 Q56 76 38 74 Q56 72 58 50 Z", 8.2),
        # Clean 5-petal sakura flower centered-right with breathing room from orbit
        P(
            "M116 56 C124 48 134 56 128 66 C138 68 138 80 128 84 "
            "C132 94 122 100 116 92 C110 100 100 94 104 84 "
            "C94 80 94 68 104 66 C98 56 108 48 116 56 Z",
            7.8,
        ),
        D(116, 75, 4.5),
        # Wide sweeping outer orbital ribbon framing right side without touching petals
        P("M94 34 C156 26 178 68 156 112", 8.8),
    ],

    # 11. Ghost Downloader (com.xychr.ghostdownloader): official smiling cute cartoon ghost
    "ghost_downloader": [
        # Plump ghost head + tiny side nubs + 3-scallop wavy skirt
        P(
            "M44 104 C44 54 64 32 96 32 C128 32 148 54 148 104 "
            "C160 108 162 122 148 128 L146 144 C138 156 124 156 116 146 "
            "C108 158 84 158 76 146 C68 156 54 156 46 144 L44 128 "
            "C30 122 32 108 44 104 Z",
            10.5,
        ),
        # Cute round eyes + happy wide D-smile
        D(76, 86, 8.5),
        D(116, 86, 8.5),
        P("M80 106 H112 C112 124 80 124 80 106 Z", 8.5),
    ],

    # 12. HamHub (com.hamhub.app): adorable chubby hamster holding round play button
    "hamhub": [
        # Hamster ears, crown & chubby cheeks framing the play button
        P(
            "M72 132 C54 136 36 126 36 108 C36 96 42 88 50 84 "
            "C50 70 54 60 62 54 C56 38 72 32 82 46 C90 42 102 42 110 46 "
            "C120 32 136 38 130 54 C138 60 142 70 142 84 "
            "C150 88 156 96 156 108 C156 126 138 136 120 132",
            10,
        ),
        # Cute hamster dot eyes & tiny nose
        D(74, 80, 6.5),
        D(118, 80, 6.5),
        D(96, 92, 4.5),
        # Signature round play-button badge nestled at bottom center
        C(96, 132, 24, 9.5),
        P("M90 121 L108 132 L90 143 Z", 7.8),
    ],

    # 13. Linglass (app.linglass.mobile): pure minimalist twin angled glass panes (exact Play ref)
    "linglass": [
        # Left glass pane
        P("M96 42 L44 50 C36 51 32 58 32 66 V126 C32 134 36 141 44 142 L96 150 Z", 10.5),
        # Right glass pane
        P("M96 42 L148 50 C156 51 160 58 160 66 V126 C160 134 156 141 148 142 L96 150", 10.5),
        # Subtle glass sheen diagonal on right pane
        P("M116 74 L138 96 M116 98 L130 112", 8.5),
    ],

    # 14. Marco Movie (com.pilipala.marcomovie): sleek flowing 3D filmstrip ribbon forming an 'M'
    "marco_movie": [
        # Continuous flowing filmstrip M wave (top & bottom ribbon borders)
        P("M32 126 C44 64 72 44 92 66 L104 98 C114 120 134 94 156 54", 10),
        P("M48 144 C60 88 76 74 88 88 L100 120 C114 146 140 120 162 76", 10),
        # Ribbon end caps
        P("M32 126 L48 144 M156 54 L162 76", 9.5),
        # Filmstrip sprocket dots along the ribbon
        D(58, 92, 4.5),
        D(74, 72, 4.5),
        D(128, 108, 4.5),
        D(144, 86, 4.5),
    ],

    # 15. MyDouyin TV (dev.margbug.mydouyin.tv): sleek rounded TV screen + stand framing bold Douyin note
    "mydouyin_tv": [
        # Clean TV bezel & minimalist stand bar
        R(28, 38, 136, 98, 18, 10),
        P("M68 154 H124", 10.5),
        # Iconic bold Douyin eighth note centered inside TV screen
        P("M102 58 V106 C102 120 78 122 74 110 C70 98 82 90 94 92", 9.8),
        P("M102 58 C106 70 114 76 124 76", 9.8),
    ],

    # 16. OGM (cc.oogm): official wide-eyed Pac-Man ghost w/ huge saucer eyes & wavy hem
    "ogm_app": [
        # Tall straight-sided arch ghost body + 3-wave scalloped hem
        P(
            "M40 152 V88 C40 50 64 32 96 32 C128 32 152 50 152 88 V152 "
            "C140 138 126 138 116 152 C106 138 86 138 76 152 C66 138 52 138 40 152",
            10.5,
        ),
        # Iconic huge round saucer eyes w/ off-center dot pupils
        C(74, 88, 17, 9.5),
        D(79, 88, 4.8),
        C(118, 88, 17, 9.5),
        D(123, 88, 4.8),
    ],

    # 17. QQ音乐简洁版 (com.tencent.freemusic): classic QQ Music broken circle + eighth note + Lite pill
    "qq_music_lite": [
        # Broken QQ Music circle (gap at bottom-right for Lite pill)
        P("M134 62 A54 54 0 1 0 104 148", 10.5),
        # Iconic QQ Music eighth note
        C(86, 114, 17, 10.5),
        P("M103 114 V50 L132 42", 10.5),
        # Compact rounded 'L' (Lite) badge bottom-right
        R(116, 124, 44, 34, 11, 8.5),
        P("M132 133 V149 H146", 7.2),
    ],

    # 18. Today (ai.today.android.app.cn): official Today AI minimalist vertical colon (two stacked circles)
    "today_ai_cn": [
        C(96, 62, 23, 11.5),
        C(96, 130, 23, 11.5),
    ],

    # 19. VidHub (com.oumi.utility.media.hub): official sleek overlapping ribbon play-arrow '>'
    "vidhub_media": [
        # Sleek curved two-wing ribbon chevron '>' matching Google Play VidHub
        P(
            "M60 36 C54 62 66 78 98 96 C66 114 54 130 60 156 "
            "C98 142 132 118 148 104 C154 99 154 93 148 88 "
            "C132 74 98 50 60 36 Z",
            10.5,
        ),
        # Signature inner overlapping ribbon crease
        P("M98 96 C114 106 124 114 130 118", 9.5),
    ],

    # 20. YY (com.duowan.mobile): bold friendly rounded YY logo
    "yy_live_cn": [
        # Left Y (smooth rounded junction)
        P("M30 62 L58 104 L86 62 M58 104 V138", 12.5),
        # Right Y
        P("M106 62 L134 104 L162 62 M134 104 V138", 12.5),
    ],

    # 21. ZYMusic (com.youyun.zymusic): clean geometric ZY + floating musical eighth note
    "zymusic": [
        # Bold Z (x=28..68, y=68..126)
        P("M30 70 H68 L30 124 H68", 10),
        # Bold Y (x=80..118, y=68..126)
        P("M80 70 L99 98 L118 70 M99 98 V126", 10),
        # Musical eighth note on right
        C(138, 120, 12, 9.5),
        P("M150 120 V64 L166 58", 9.5),
    ],
}


def main():
    only = set(sys.argv[1:])
    wrote = 0
    for name, els in I.items():
        if only and name not in only:
            continue
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" fill="none" viewBox="0 0 192 192">'
            + "".join(els)
            + "</svg>\n"
        )
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        wrote += 1
    print(f"wrote {wrote} SVGs to {OUT}")


if __name__ == "__main__":
    main()
