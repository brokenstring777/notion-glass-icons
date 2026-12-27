"""v1.1.6 custom glyphs: GitHub Issue #15 (17 new icons, 192x192 Notion line style).

Run: python tools/glyphs_v116.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from glyph_prims import P, C, E, D, R, G, T  # noqa: F401

OUT = Path(__file__).resolve().parent.parent / "custom"

I = {
    # 1. 海马云电脑 (com.haima.cloudpc.mobile): real Mi Store ref — swirling cloud-seahorse line emblem
    "haima_cloudpc": [
        # Main seahorse-cloud S-crest curling left into puffy cloud belly and inner swirl
        P(
            "M118 28 C82 32 70 54 72 80 C44 82 38 118 66 124 "
            "C86 128 108 118 106 100 C104 88 86 90 88 102",
            11,
        ),
        # Right curved torso arc
        P("M94 64 C136 74 144 122 100 138", 11),
        # Seahorse lower curled tail
        P("M76 126 C58 144 74 166 104 164 C112 163 118 160 122 156", 11),
        # Upper-right detached seahorse snout/crest arc
        P("M118 46 C118 62 126 74 140 80", 11),
    ],

    # 2. 红果独立版 (com.hongguo.android): real OOIUa/hongguo-android ref — plump red-fruit w/ leaf & play triangle
    "hongguo_standalone": [
        P(
            "M96 58 C128 58 150 80 150 112 C150 144 126 166 96 166 "
            "C66 166 42 144 42 112 C42 80 64 58 96 58 Z",
            11,
        ),
        # Tilted leaf at top-right
        P("M98 48 C100 30 116 22 132 24 C128 42 114 50 98 48 Z", 10),
        # Centered play triangle
        P("M84 92 L118 112 L84 132 Z", 10.5),
    ],

    # 3. 联想云电脑 (com.lenovo.hybridworkspace): real ref — monitor w/ overlapping cloud-infinity loop & dot
    "lenovo_cloudpc": [
        # Monitor screen frame on lower-left + stand bar + screen dot
        P("M82 64 H40 C32 64 26 70 26 78 V126 C26 134 32 140 40 140 H122 C130 140 136 134 136 126 V120", 10.5),
        P("M56 156 H106", 11),
        D(48, 118, 7),
        # Overlapping cloud-infinity loop on upper-right
        P(
            "M140 66 C158 66 168 78 168 92 C168 106 156 116 142 116 H110 "
            "C88 116 74 100 74 78 C74 54 92 38 114 38 C132 38 144 50 144 66",
            11,
        ),
        C(112, 76, 12, 9.5),
    ],

    # 4. 取件快码 (com.takegai.fastcode): real fastcode-ios ref — adorable plump white duck/chick puffball
    "qujian_kuaima": [
        # Fluffy round puffball duck body w/ tiny side flippers
        P(
            "M96 34 C128 34 148 56 150 90 C164 100 162 118 148 122 "
            "C140 140 122 148 96 148 C70 148 52 140 44 122 "
            "C30 118 28 100 42 90 C44 56 64 34 96 34 Z",
            10.5,
        ),
        # Inner oval face hood cutout
        E(96, 86, 30, 26, 9),
        # Wide cute dot eyes + plump duck bill
        D(80, 81, 5.5),
        D(112, 81, 5.5),
        E(96, 97, 12, 6.5, 8.5),
        # Two tiny webbed feet at bottom
        P("M76 148 V164 M66 164 H84 M116 148 V164 M108 164 H126", 9.5),
    ],

    # 5. 网易云电脑 (com.netease.android.cloudpc): real Yingyongbao ref — tilted monitor + cloud gamepad
    "netease_cloudpc": [
        # Tilted monitor frame on left + trapezoid stand
        P("M76 54 L38 48 C31 47 26 52 26 59 V128 C26 135 31 140 38 139 L120 132 C127 131 132 126 132 120 V114", 10.5),
        P("M64 137 L58 158 H104 L98 134", 10),
        # Puffy cloud-gamepad overlapping upper-right
        P(
            "M78 112 H144 C158 112 168 101 168 88 C168 75 158 64 146 63 "
            "C142 44 126 32 108 32 C90 32 76 44 72 60 C60 63 52 74 52 86 C52 101 64 112 78 112 Z",
            10.5,
        ),
        # Gamepad D-pad + two action buttons inside cloud
        P("M86 72 V96 M74 84 H98", 9),
        D(124, 90, 6.5),
        D(142, 76, 6.5),
    ],

    # 6. 鸢梦画质助手 (com.yunxi.ntegfx): real NteGfxAssistant ref — Kazumi-style chibi cat-girl w/ ahoge & round glasses
    "yuanmeng_gfx": [
        # Cute tall cat ears + playful ahoge curl + fluffy outer hair silhouette
        P("M42 96 C38 80 34 52 38 36 L74 54 C84 50 108 50 118 54 L154 36 C158 52 154 80 150 96", 9.5),
        P("M94 50 C90 30 108 22 120 32", 8.5),
        P("M42 96 C28 118 30 148 44 162 M150 96 C164 118 162 148 148 162", 9.5),
        # Smooth parted Kazumi curved bangs (clean gap above round glasses!)
        P("M46 98 C62 84 78 78 94 92 C110 78 128 84 146 98", 9),
        # Soft round chibi chin
        P("M54 140 C66 158 80 166 96 166 C112 166 126 158 138 140", 9.5),
        # Iconic big round glasses + bridge + cute glossy anime dot eyes inside
        C(72, 120, 18, 8.5),
        C(120, 120, 18, 8.5),
        P("M90 119 H102", 8.5),
        D(73, 121, 5.5),
        D(119, 121, 5.5),
        # Delicate sweet smile
        P("M89 147 Q96 153 103 147", 8.5),
    ],

    # 7. 枳生天气 (com.zhisheng.weather): real ZhishengWeather IconCharacter ref — Kazumi weather girl w/ floating sun-cloud
    "zhisheng_weather": [
        # Graceful sweeping outer hair curtain (xiaodou/kazumi proportions)
        P("M34 164 C28 106 42 46 94 44 C114 44 128 50 138 60", 10),
        P("M152 86 C162 114 162 142 156 164", 10),
        # Soft parted curved bangs + side hair ribbon framing wide open face
        P("M44 164 C40 132 46 98 60 84 C72 96 84 98 96 76 C108 94 124 100 140 94 C148 112 150 138 144 164", 9.5),
        # Soft chin
        P("M56 144 C68 160 82 166 96 166 C110 166 124 160 136 144", 9.5),
        # Expressive cute anime eyes w/ curved upper lashes + gentle smile
        P("M64 118 Q75 110 86 118 M106 118 Q117 110 128 118", 8.5),
        E(76, 128, 6, 8.5, 8.5),
        E(116, 128, 6, 8.5, 8.5),
        P("M89 148 Q96 154 103 148", 8.5),
        # Crisp detached cloud + peeking sun hairclip at upper-right
        P("M126 68 H156 C164 68 168 62 166 55 C164 49 158 47 152 48 C148 39 134 39 130 48 C122 49 118 57 120 63 C121 66 123 68 126 68 Z", 8),
        P("M146 37 C152 27 166 29 168 41", 7.5),
    ],

    # 8. BiliPai (com.android.purebilibili): real BlueSnowMaidV2 ref — Kazumi chibi snow-maid w/ frilly headband & bows
    "bilipai": [
        # Distinct frilly 3-scallop maid headband arching high on top
        P("M42 74 C48 52 64 44 78 48 C86 34 106 34 114 48 C128 44 144 52 150 74", 9.5),
        P("M48 76 Q96 58 144 76", 8.5),
        # Cute side ribbon loops at temples
        P("M42 78 C26 74 26 94 42 94 M150 78 C166 74 166 94 150 94", 8.5),
        # Flowing outer hair curtain framing face
        P("M40 94 C30 118 32 146 42 164 M152 94 C162 118 160 146 150 164", 9.5),
        # Smooth parted Kazumi bangs (clean curved strands, zero jagged clutter)
        P("M48 100 C62 84 78 82 92 96 C104 80 124 84 144 100", 9),
        # Soft chin
        P("M56 140 C68 158 82 166 96 166 C110 166 124 158 136 140", 9.5),
        # Big sparkling anime eyes w/ upper lashes + sweet happy smile
        P("M64 116 Q75 108 86 116 M106 116 Q117 108 128 116", 8.5),
        E(76, 126, 6.5, 9, 8.5),
        E(116, 126, 6.5, 9, 8.5),
        P("M88 146 Q96 154 104 146", 8.5),
    ],

    # 9. CyIME (com.cyletix.cyime): real Cyletix/CyIME ref — 4 folded pinwheel triangles around hollow center
    "cyime": [
        # Top folded ribbon wedge
        P("M72 34 H122 L106 62 L72 34 Z", 9.5),
        # Right folded ribbon wedge
        P("M158 72 V122 L130 106 L158 72 Z", 9.5),
        # Bottom folded ribbon wedge
        P("M120 158 H70 L86 130 L120 158 Z", 9.5),
        # Left folded ribbon wedge
        P("M34 120 V70 L62 86 L34 120 Z", 9.5),
        # 4 outer connecting diagonal ribbon edges
        P("M122 34 L158 72 M158 122 L120 158 M70 158 L34 120 M34 70 L72 34", 9.5),
    ],

    # 10. DFRoot (df.root): real diabl0w/DFRoot ref — DirtyFrag fragmentation hand grenade
    "dfroot": [
        # Grooved oval grenade body
        P("M66 72 C52 84 48 112 58 138 C66 156 80 164 96 164 C112 164 126 156 134 138 C144 112 140 84 126 72 Z", 10.5),
        # Sparse clean fragmentation grooves (legible at 72px)
        P("M56 102 Q96 108 136 102 M58 130 Q96 136 134 130 M96 74 V162", 8.5),
        # Top neck & fuse head
        P("M80 72 V52 H112 V72 M72 52 H126", 10),
        # Curved safety lever along right side
        P("M126 52 C146 58 154 84 156 120", 10),
        # Pull ring on upper-left
        C(58, 56, 12, 9),
    ],

    # 11. JMComicX (dev.jmx.client): real Sakura-TWT/JMComicX ref — Kazumi chibi twin-tail girl w/ whale badge
    "jmcomicx": [
        # Smooth domed crown + puffy flaring twin-tails on both sides
        P("M42 98 C38 56 60 38 96 38 C122 38 140 48 148 70", 9.5),
        P("M42 98 C24 112 24 140 36 160 M150 98 C168 112 168 140 156 160", 9.5),
        # Airy soft curved bangs framing wide open chibi face
        P("M46 102 C60 84 78 78 94 94 C108 78 128 84 146 102", 9),
        # Soft round chibi cheeks & chin
        P("M52 126 C58 152 74 166 96 166 C118 166 134 152 140 126", 9.5),
        # Big expressive cute anime eyes w/ lashes + cheeky open chibi smile
        P("M64 114 Q75 106 86 114 M106 114 Q117 106 128 114", 8.5),
        E(75, 124, 6.5, 9, 8.5),
        E(117, 124, 6.5, 9, 8.5),
        P("M84 144 H108 C106 155 86 155 84 144 Z", 8),
        # Signature miniature JM whale hairclip cleanly perched at upper-right
        P("M132 58 C132 42 154 42 156 56 C156 66 140 68 132 62 M156 56 L168 48", 8),
    ],

    # 12. Matter (org.kazusa.matter): real HapeLee/Matter ref — clean Kazusa cat-ear girl inside circular frame
    "matter_kazusa": [
        C(96, 96, 70, 9.5),
        # Iconic big perky cat ears + smooth asymmetric parted Kazusa bob silhouette (airy & clean)
        P("M52 104 C50 84 52 62 58 46 L82 64 C90 61 102 61 110 64 L134 46 C140 62 142 84 140 104", 9),
        # Graceful sweeping side-parted bangs across forehead
        P("M54 102 C72 82 96 76 118 88 C128 94 134 102 138 112", 8.5),
        # Clean gentle chin curve + soft cute minimal anime eyes
        P("M64 124 C72 142 84 148 96 148 C108 148 120 142 128 124", 8.5),
        P("M76 114 Q82 109 88 114 M104 114 Q110 109 116 114", 8),
        P("M64 90 L76 86", 7.5),
    ],

    # 13. Moonlight V+ (com.limelight.qiin): real qiin2333/moonlight-vplus ref — 8-slice watermelon wheel
    "moonlight_vplus": [
        C(96, 96, 66, 11),
        # 4 diameters = 8 Moonlight slices
        P("M96 30 V162 M30 96 H162 M49 49 L143 143 M143 49 L49 143", 8.5),
        # 8 symmetric watermelon seeds nestled cleanly at mid-radius of each slice
        D(113, 55, 4.8),
        D(137, 79, 4.8),
        D(137, 113, 4.8),
        D(113, 137, 4.8),
        D(79, 137, 4.8),
        D(55, 113, 4.8),
        D(55, 79, 4.8),
        D(79, 55, 4.8),
    ],

    # 14. MyGoolApk (com.lemonfish.mycoolapkgo): real XiaoMengXinX/MyGoolApk ref — flowing CA ribbon + dot
    "mygoolapk": [
        P(
            "M96 76 C84 56 54 56 42 74 C30 92 34 122 54 132 "
            "C74 142 94 124 106 94 L120 62 C123 56 129 56 132 62 L146 106",
            12,
        ),
        D(154, 130, 7.5),
    ],

    # 15. OctoJet (com.octojet.app): real Siyyane/octojet ref — sleek bold hollow geometric O-ring torus
    "octojet": [
        C(96, 96, 62, 11.5),
        C(96, 96, 33, 10.5),
    ],

    # 16. Phantom (com.phantom): iconic floating ghost/phantom silhouette w/ bold capsule eyes
    "phantom_app": [
        P(
            "M44 138 C42 72 60 36 98 36 C136 36 154 72 150 132 "
            "C148 152 134 156 124 142 C116 132 106 132 100 144 "
            "C92 158 76 158 70 144 C64 134 54 148 44 138 Z",
            11,
        ),
        P("M82 82 V98 M112 82 V98", 12),
    ],

    # 17. Piko (dev.piko): real NihilDigit/piko ref — cute cat-eared rounded screen face w/ capsule eyes & smile
    "piko_app": [
        P(
            "M56 64 L54 44 C54 36 62 34 68 38 L82 54 H110 L124 38 "
            "C130 34 138 36 138 44 L136 64 C150 68 158 80 158 96 V126 "
            "C158 144 144 156 126 156 H66 C48 156 34 144 34 126 V96 C34 80 42 68 56 64 Z",
            11,
        ),
        P("M76 92 V112 M116 92 V112", 12),
        P("M86 128 Q96 138 106 128", 10),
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
