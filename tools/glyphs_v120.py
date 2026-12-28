"""v1.2.0 custom glyphs: GitHub Issue #16 (38 new icons, 192x192 Notion line style).

Run: python tools/glyphs_v120.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from glyph_prims import P, C, E, D, R, G, T, K, GR  # noqa: F401

OUT = Path(__file__).resolve().parent.parent / "custom"

I = {
    # 1. 中租移動生活 (tw.com.chailease.android.digitalplatform): sleek Chailease car-roof curve + car + horizon
    "chailease_life": [
        # Signature Chailease sweeping car-roofline curve
        P("M34 94 C54 60 98 46 146 66 L162 84", 10.5),
        # Lower sleek car silhouette with wheel arches
        P("M32 108 H48 M78 108 H114 M144 108 H160 C162 96 156 84 142 84 H50 C36 84 30 94 32 108", 9.5),
        C(63, 108, 14, 9.5),
        C(129, 108, 14, 9.5),
        # Sweeping horizon road curve below
        P("M28 144 Q96 160 164 144", 10.5),
    ],

    # 2. 分期趣 (tw.com.gogopay.www): bold stylized geometric 分 with checkmark leg
    "gogopay_tw": [
        # Upper slanted roof strokes of 分
        P("M44 76 L84 38", 11.5),
        P("M108 38 L148 76", 11.5),
        # Lower-left checkmark stroke (signature GoGoPay motif)
        P("M44 114 L64 138 L92 102", 11),
        # Lower-right 刀 bar + curved hook
        P("M78 92 H142 C142 128 134 148 114 148 H104", 11.5),
    ],

    # 3. 台中通TCPASS (tw.com.event.funtaichung): smiling dome mascot w/ antenna, wink & smile arc
    "taichung_tcpass": [
        # Antenna nub on top
        P("M96 46 V28", 10.5),
        # Rounded smiling badge/robot head dome + side ear bumps
        P(
            "M40 106 C32 104 30 92 40 88 C44 60 66 46 96 46 "
            "C126 46 148 60 152 88 C162 92 160 104 152 106",
            10.5,
        ),
        # Left cheerful dot eye + right happy wink arc
        D(74, 84, 7.5),
        P("M106 86 Q118 74 130 86", 9.5),
        # Signature wide golden smiling chin arc below
        P("M52 122 Q96 154 140 122", 11.5),
    ],

    # 4. 台灣虎航 (com.tigerair): airplane vertical tail fin with bold undulating tiger stripes
    "tigerair_tw": [
        # Swept airplane tail fin outline
        P("M34 156 L112 36 C115 32 120 30 126 30 H156 L136 156 Z", 10.5),
        # Bold curved diagonal-vertical tiger stripes flowing up along the fin
        P("M64 154 C74 128 84 106 104 82", 9.5),
        P("M88 154 C98 118 112 82 134 36", 9.5),
        P("M112 154 C122 124 132 94 146 64", 9.5),
    ],

    # 5. 台灣彩券 (com.taiwanlottery.newmobileselect): notched lottery ticket w/ lucky star & heart seal
    "taiwan_lottery": [
        # Notched ticket body (open at bottom-right where seal overlaps)
        P(
            "M104 142 H38 C32 142 28 138 28 132 V108 A12 12 0 0 0 28 84 V60 "
            "C28 54 32 50 38 50 H154 C160 50 164 54 164 60 V84 A12 12 0 0 0 164 102",
            10,
        ),
        # Lucky 4-point sparkle star on ticket
        P("M78 68 Q80 94 104 96 Q80 98 78 122 Q76 98 52 96 Q76 94 78 68 Z", 9),
        # Overlapping round "We are family" heart seal at bottom-right
        C(134, 130, 28, 9.5),
        P(
            "M134 144 C122 136 118 128 121 122 C124 116 131 118 134 123 "
            "C137 118 144 116 147 122 C150 128 146 136 134 144 Z",
            7.5,
        ),
    ],

    # 6. 全支付 (com.pxpayplus.app): crisp 全支付 above the iconic wide smiling arc
    "pxpay_plus": [
        # 全 (x=30..64, y=54..104)
        P("M47 52 L28 74 M47 52 L66 74 M36 76 H58 M47 76 V102 M32 90 H62 M28 104 H66", 7.8),
        # 支 (x=78..114, y=54..104)
        P("M78 66 H114 M96 52 V78 M82 78 H110 L82 104 M84 82 L114 104", 7.8),
        # 付 (x=126..162, y=54..104)
        P("M136 52 L124 78 M132 70 V104 M138 72 H164 M154 52 V102 L146 102 M142 82 L148 92", 7.8),
        # Signature wide bold PXPay Plus smiling arc underneath
        P("M54 126 Q96 160 138 126", 12),
    ],

    # 7. 秀泰影城 (tw.com.maimai.showtimes): iconic Showtimes stepped cinema blocks + square dot
    "showtimes_tw": [
        # Stepped cinema screen / S-block outline
        P("M34 94 H76 V52 H158 V96 H94 V136 H34 Z", 10.5),
        # Signature detached bottom-right square dot
        R(118, 114, 28, 28, 5, 10.5),
    ],

    # 8. 易遊網 (com.eztravel): tilted rounded square tag with bold diagonal e-channel notches
    "eztravel_tw": [
        G(
            -12,
            # Tilted rounded-square badge interrupted by ezTravel's two iconic diagonal notches
            P(
                "M120 40 H64 C50 40 40 50 40 64 V120 C40 130 46 138 54 142 "
                "L82 114 C90 106 102 106 112 112",
                11,
            ),
            P(
                "M72 152 H128 C142 152 152 142 152 128 V72 C152 62 146 54 138 50 "
                "L110 78 C102 86 90 86 80 80",
                11,
            ),
        ),
    ],

    # 9. 將來銀行 (com.nextbank.ncbportal): sleek twin diagonally-beveled split-N ribbons
    "nextbank_tw": [
        # Left folded diagonal capsule
        P(
            "M42 54 C42 44 52 40 60 48 L88 76 V138 "
            "C88 148 78 152 70 144 L42 116 Z",
            10.5,
        ),
        # Right complementary diagonal capsule (forming Next Bank split N)
        P(
            "M104 54 C104 44 114 40 122 48 L150 76 V138 "
            "C150 148 140 152 132 144 L104 116 Z",
            10.5,
        ),
        # Subtle inner bridge diagonal connecting the N
        P("M88 86 L104 102", 10.5),
    ],

    # 10. 逗Pay (com.doughpack): plump minimalist purse pouch with heart clasp at top
    "doughpack_pay": [
        # Cute heart nestled at the top apex
        P(
            "M96 64 C84 56 78 48 82 40 C86 34 93 36 96 42 "
            "C99 36 106 34 110 40 C114 48 108 56 96 64 Z",
            9,
        ),
        # Tapered plump pouch body
        P(
            "M50 152 C38 152 32 142 36 130 L58 72 C62 60 76 58 84 68 L96 82 "
            "L108 68 C116 58 130 60 134 72 L156 130 C160 142 154 152 142 152 Z",
            10.5,
        ),
        # Inner curved pouch opening bar
        P("M64 128 H128", 10.5),
    ],

    # 11. 發票載具 (money.com.invoicemanager): stylized geometric 發 with top-right barcode stripes
    "invoice_carrier_tw": [
        # Top-left stepped strokes of 發
        P("M44 48 H76 V68 H46 V86 H78", 9.5),
        # Top-right iconic 3 vertical carrier barcode stripes
        P("M102 46 V82 M122 46 V82 M142 46 V82", 10),
        # Bottom-left 弓
        P("M44 104 H82 V124 H48 V146 H84", 9.5),
        # Bottom-right 又
        P("M102 104 H144 L104 146 M108 112 L148 146", 9.5),
    ],

    # 12. 統一精工 (tw.com.mech_smile.app): flowing cursive Smile logo + cheerful underline swoosh
    "smile_mech_tw": [
        # Stylized sweeping S
        P("M62 66 C56 54 38 56 36 70 C34 84 62 84 60 100 C58 114 38 116 30 106", 9.5),
        # Flowing m
        P("M72 110 V82 C76 74 86 76 86 86 V110 M86 86 C90 74 100 76 100 86 V110", 8.5),
        # i + dot
        P("M114 82 V110", 8.5),
        D(114, 66, 5),
        # tall l
        P("M128 58 V110", 8.5),
        # clean e
        P("M142 96 H162 C164 80 142 78 140 94 C138 110 156 114 164 106", 8.5),
        # Signature joyful smile underline arc
        P("M46 132 Q96 154 148 128", 10),
    ],

    # 13. 街口支付 (com.jkos.app): bold rounded Chinese character 街
    "jkopay_tw": [
        # Left 彳
        P("M58 44 L36 66 M60 72 L34 98 M48 86 V150", 9.5),
        # Center 圭 (two stacked 土)
        P("M76 62 H112 M94 42 V84 M72 84 H116 M76 112 H112 M94 94 V142 M72 146 L116 136", 9.0),
        # Right 亍
        P("M126 54 H156 M124 84 H160 M144 84 V144 C144 150 138 152 130 148", 9.5),
    ],

    # 14. 雷霆戰機：集結 (com.aly.global.tf.gp): dynamic arcade space fighter jet tilted up-right
    "thunder_fighter": [
        G(
            35,
            # Sleek sharp fuselage & nose cone
            P("M96 26 L110 66 L108 136 L96 150 L84 136 L82 66 Z", 9.5),
            # Broad swept delta wings + wingtip cannons
            P("M84 78 L34 114 L40 128 L84 114", 9.5),
            P("M108 78 L158 114 L152 128 L108 114", 9.5),
            P("M46 96 V78 M146 96 V78", 8.5),
            # Cockpit canopy
            E(96, 82, 7, 16, 8),
            # Twin booster trails
            P("M86 154 V166 M106 154 V166", 9),
        ),
    ],

    # 15. 蒸氣天堂 (com.tencent.heaven): Vape Heaven emblem — halo, vape pod, twin angel wings & cloud
    "steam_heaven_tw": [
        # Floating angel halo
        E(96, 36, 26, 8, 9),
        # Center sleek vaporizer body + narrow mouthpiece
        P("M88 56 H104 V72 H112 V136 H80 V72 H88 Z", 9.5),
        # Left & right stylized angel wings
        P("M72 86 C50 76 34 64 26 52 C28 74 38 90 54 98 C40 104 42 118 60 122", 9),
        P("M120 86 C142 76 158 64 166 52 C164 74 154 90 138 98 C152 104 150 118 132 122", 9),
        # Billowing vapor cloud arc underneath
        P("M44 148 C48 134 66 134 74 144 C84 134 108 134 118 144 C126 134 144 134 148 148", 9.5),
    ],

    # 16. 監理服務 (gov.mvdis.m3.emv.app.phone): globe with sweeping curved road arcs + heart emblem
    "mvdis_tw": [
        # Outer globe circle
        C(96, 96, 62, 10.5),
        # Prominent heart nestled in upper-left quadrant
        P(
            "M74 104 C56 92 48 80 53 68 C58 58 69 60 74 68 "
            "C79 60 90 58 95 68 C100 80 92 92 74 104 Z",
            9,
        ),
        # Sweeping intersecting highway / meridian ribbons across globe
        P("M106 36 C126 66 126 120 98 156", 9.5),
        P("M46 134 C82 112 122 104 156 112", 9.5),
        P("M108 74 C128 70 144 72 154 78", 9),
    ],

    # 17. 遠傳心生活 (com.fetself): iconic FarEasTone FET with top right-pointing half-arrow
    "fet_heartlife": [
        # Signature FarEasTone right-pointing top half-arrow
        P("M34 62 H154 L132 42", 11),
        # Bold F (x=36..66, y=82..136)
        P("M64 82 H38 V136 M38 108 H60", 10.5),
        # Bold E (x=82..112, y=82..136)
        P("M110 82 H82 V136 H112 M82 108 H106", 10.5),
        # Bold T (x=124..158, y=82..136)
        P("M124 82 H158 M141 82 V136", 10.5),
        # Clean bottom accent bar
        P("M38 154 H154", 9.5),
    ],

    # 18. AFTEE (tw.netprotections.afteeapp): clean circle enclosing >| skip-forward mark
    "aftee_tw": [
        C(96, 96, 60, 11),
        P("M72 68 L106 96 L72 124", 11.5),
        P("M122 68 V124", 11.5),
    ],

    # 19. AstroBox (moe.astralsight.astrobox): rounded box + inner circle + 4-point sparkle star
    "astrobox": [
        R(32, 32, 128, 128, 34, 10),
        C(96, 96, 44, 9.5),
        P("M96 64 Q98 94 128 96 Q98 98 96 128 Q94 98 64 96 Q94 94 96 64 Z", 9.5),
        D(138, 54, 6),
    ],

    # 20. Bankee+ (com.feib.bankeeplus): adorable smiling 'e' mascot + tiny buddy on top-left
    "bankee_plus": [
        # Tiny buddy 'e' bubble perched at top-left
        C(66, 44, 17, 9),
        D(62, 41, 3.5),
        D(72, 41, 3.5),
        # Main chunky cheerful 'e' character body
        P(
            "M138 134 C124 154 78 160 56 138 C36 118 40 82 68 68 "
            "C98 54 140 66 146 96 C148 106 142 114 130 114 H76",
            11,
        ),
        # Cute wide eyes & happy grin inside upper loop
        D(88, 86, 5.5),
        D(112, 86, 5.5),
        P("M92 98 Q100 106 108 98", 7.5),
    ],

    # 21. BitoPro (com.bitoex.bitopronew): bold italic B inside orbital speed rings & streaks
    "bitopro": [
        # Orbital rings embracing B
        P("M116 38 C72 40 54 66 54 96 C54 128 74 152 116 154", 9.5),
        P("M132 48 C150 62 156 80 154 102", 9),
        # Left speed streaks
        P("M26 78 H44 M22 96 H44 M28 114 H46", 9.5),
        # Bold italicized B
        K(
            -12,
            P(
                "M82 64 V128 H114 C128 128 132 114 124 102 C120 96 112 94 104 94 H82 "
                "M82 64 H110 C124 64 128 78 120 88 C116 92 110 94 104 94",
                10.5,
            ),
        ),
    ],

    # 22. Cue (ai.manus.agents): cute winking gear/cloud blob + roomy speech bubble above
    "cue_manus": [
        # Clean roomy speech bubble on top
        P(
            "M50 24 H142 C150 24 156 30 156 38 V66 C156 74 150 80 142 80 "
            "H108 L96 92 L84 80 H50 C42 80 36 74 36 66 V38 C36 30 42 24 50 24 Z",
            9.2,
        ),
        # Crisp spaced 'Cue' inside bubble (y=41..63)
        P("M74 43 C60 41 58 63 74 61", 7.4),
        P("M88 45 V57 C88 64 104 64 104 57 V45", 7.4),
        P("M118 53 H134 C134 42 118 42 118 53 C118 64 130 64 135 59", 7.4),
        # Larger cute scalloped gear/cloud head peeking below
        P(
            "M36 160 C30 146 34 132 46 124 C44 108 58 98 74 100 "
            "C84 90 108 90 118 100 C134 98 148 108 146 124 "
            "C158 132 162 146 156 160",
            10.5,
        ),
        # Wide open O left eye + expressive < winking right eye
        C(74, 134, 13, 9.5),
        P("M130 122 L110 134 L130 146", 10),
    ],

    # 23. e點通 (com.fbs): Fubon circular 'e' emblem + upward securities trend line
    "fbs_edot": [
        # Outer circular badge
        C(96, 96, 62, 10),
        # Bold Fubon circular 'e' in upper/center area
        P("M70 84 H122 C124 58 72 56 70 84 C68 106 100 112 118 102", 10),
        # Prominent stock trend zigzag below
        P("M60 134 L82 118 L100 128 L130 108 M118 106 H132 V120", 9),
    ],

    # 24. FLYGO (com.larvata.flygo): graceful soaring feather / wing silhouette
    "flygo_tw": [
        # Sleek sweeping wing/feather contour with signature lower notch
        P(
            "M40 150 C52 104 94 56 150 38 C140 76 118 106 94 124 "
            "L106 118 C92 134 68 146 40 150 Z",
            10.5,
        ),
        # Graceful central quill curve
        P("M52 142 Q94 102 132 58", 9),
    ],

    # 25. GigSky (com.gigsky.gigsky): bold G + signature rounded-frame S monogram
    "gigsky": [
        # Clean rounded G (x=28..84, y=64..128)
        P("M80 72 C68 62 32 64 32 96 C32 128 72 132 84 116 V98 H62", 10.5),
        # Signature GigSky boxed/capsule S (x=98..162, y=64..128)
        P(
            "M158 74 C158 66 150 64 140 64 H114 C102 64 98 70 98 80 "
            "C98 90 104 94 116 94 H142 C154 94 160 100 160 110 "
            "C160 122 152 128 140 128 H108 C100 128 98 124 98 118",
            10.5,
        ),
    ],

    # 26. HAPPY GO (com.ddim.happygo): clean stacked HAPPY above bold chunky GO
    "happygo_tw": [
        # Compact crisp HAPPY (y=46..74, sw=7.5)
        P("M34 46 V74 M50 46 V74 M34 60 H50", 7.2),
        P("M60 74 L70 46 L80 74 M64 65 H76", 7.2),
        P("M90 74 V46 H102 C110 46 110 60 102 60 H90", 7.2),
        P("M118 74 V46 H130 C138 46 138 60 130 60 H118", 7.2),
        P("M144 46 L154 60 L164 46 M154 60 V74", 7.2),
        # Giant bold chunky GO below (y=96..150, sw=12)
        P("M88 104 C74 92 40 94 40 123 C40 152 76 156 90 142 V124 H70", 12),
        C(132, 123, 27, 12),
    ],

    # 27. iPASS MONEY (com.ipass.ipassmoney): rounded iPASS top pill + aligned bold MONEY bottom
    "ipass_money": [
        # Top pill card containing iPASS
        R(28, 36, 136, 58, 16, 9.5),
        # i P A S S (y=53..78)
        P("M44 58 V78", 7.6),
        D(44, 48, 4.2),
        P("M58 78 V52 H70 C78 52 78 66 70 66 H58", 7.6),
        P("M84 78 L94 52 L104 78 M88 70 H100", 7.6),
        P("M126 55 C118 50 110 56 114 63 C118 67 128 68 126 75 C124 80 114 80 110 76", 7.6),
        P("M150 55 C142 50 134 56 138 63 C142 67 152 68 150 75 C148 80 138 80 134 76", 7.6),
        # Bottom MONEY (aligned x=32..160, y=114..146)
        P("M32 146 V114 L44 132 L56 114 V146", 7.8),
        C(76, 130, 13.5, 7.8),
        D(76, 130, 4.5),
        P("M98 146 V114 L116 146 V114", 7.8),
        P("M138 114 H124 V146 H138 M124 130 H136", 7.8),
        P("M144 114 L152 128 L160 114 M152 128 V146", 7.8),
    ],

    # 28. Kryoto (to.kryo.mobile): official Kryoto-Dev/kryoto-mobile bold geometric K//
    "kryoto": [
        # Bold blocky K
        P("M34 52 V140", 12.5),
        P("M78 52 L42 96 L82 140", 12.5),
        # Twin bold parallel diagonal slashes //
        P("M98 140 L124 52", 12.5),
        P("M132 140 L158 52", 12.5),
    ],

    # 29. LINE Pay (com.linepaytw.upay): bold LINE above rounded Pay pill
    "linepay_tw": [
        # LINE (y=46..80)
        P("M36 46 V80 H56", 9.5),
        P("M70 46 V80", 9.5),
        P("M86 80 V46 L112 80 V46", 9.5),
        P("M154 46 H130 V80 H154 M130 63 H148", 9.5),
        # Rounded Pay badge below
        R(32, 96, 128, 56, 16, 9.5),
        # Pay (y=110..138)
        P("M56 138 V110 H72 C82 110 82 125 72 125 H56", 8.8),
        P("M96 118 C108 116 110 124 110 138 M110 127 C94 125 90 138 102 138 C108 138 110 134 110 132", 8.5),
        P("M124 116 L134 134 L144 116 M134 134 L128 144", 8.5),
    ],

    # 30. MaiCoin (com.maicoin.maicoin): iconic stylized geometric 币
    "maicoin": [
        # Top wide bar
        P("M44 46 H148", 11.5),
        # Center vertical stem
        P("M96 46 V152", 11.5),
        # Symmetrical rounded 巾 loop
        P("M46 146 V84 C46 74 54 68 64 68 H128 C138 68 146 74 146 84 V134 C146 144 138 150 128 150 H116", 11.5),
    ],

    # 31. Peach (com.flypeach.flypeach): Peach Aviation layered minimalist curved hills/petals
    "peach_air": [
        # Clean rounded square frame
        R(34, 34, 124, 124, 28, 10.5),
        # Three iconic overlapping Peach Aviation organic curves
        P("M34 80 C68 70 96 92 86 122", 10),
        P("M158 64 C112 72 90 108 106 158", 10),
        P("M34 114 C72 108 110 126 132 158", 10),
    ],

    # 32. Pi 拍錢包 (tw.com.pchome.android.pi): bold friendly Pi wordmark
    "pi_wallet_tw": [
        # Big clean P
        P("M46 146 V46 H86 C110 46 112 96 86 96 H46", 13),
        # Bold i + generous dot
        P("M138 80 V146", 13),
        D(138, 52, 9.5),
    ],

    # 33. Richart (tw.com.taishinbank.richart): iconic generous terrier dog head + bow tie
    "richart_tw": [
        # Signature Richart terrier head & elongated muzzle facing right
        P(
            "M74 44 C104 38 140 54 162 80 C168 88 162 104 148 104 "
            "C132 104 122 98 112 106 C98 116 80 120 66 116",
            10.5,
        ),
        # Folded floppy terrier ear draping left
        P(
            "M74 44 C48 42 28 68 34 96 C38 114 58 118 68 102 "
            "C76 88 76 66 74 44 Z",
            10.5,
        ),
        # Cute eye & snout nose tip
        D(104, 68, 6.2),
        D(158, 82, 6.2),
        # Iconic Richart bow tie under chin
        P("M74 132 L96 144 L74 156 Z", 9),
        P("M118 132 L96 144 L118 156 Z", 9),
        D(96, 144, 6),
    ],

    # 34. TMDb (org.chromium.webapk.aa544cddb0cb9b0a6_v2): official TM [bar-pill] / [bar-pill] DB mark
    "tmdb_web": [
        # Row 1: T M + sleek horizontal bar-pill (with inner bar so it never reads as 'O')
        P("M28 52 H56 M42 52 V86", 9.5),
        P("M64 86 V52 L78 74 L92 52 V86", 9.2),
        R(106, 58, 58, 22, 11, 9.2),
        P("M118 69 H152", 7.5),
        # Row 2: sleek horizontal bar-pill + D B
        R(28, 112, 58, 22, 11, 9.2),
        P("M40 123 H74", 7.5),
        P("M98 106 V140 H112 C126 140 126 106 112 106 Z", 9.5),
        P(
            "M136 106 V140 H152 C164 140 164 123 152 123 H136 "
            "M136 106 H150 C162 106 162 123 150 123",
            9.2,
        ),
    ],

    # 35. uTagGo (com.fetci.etaggo): winking arrow-eye + dot-eye + wide smile
    "utaggo_tw": [
        # Left arrow eye ->
        P("M44 82 H88 M68 62 L88 82 L68 102", 12),
        # Right solid dot eye
        D(132, 82, 15),
        # Wide cheerful smile arc
        P("M52 122 Q96 154 140 122", 12.5),
    ],

    # 36. Visit Japan Web (org.chromium.webapk.ae3bce612ddb7811d_v2): official landing jet + runway bar
    "visit_japan_web": [
        # Descending airplane fuselage + tail fin
        P(
            "M40 56 L42 38 L58 42 L74 68 L138 82 C154 86 160 98 156 108 "
            "C152 114 140 112 124 108 L54 90 C44 86 38 78 38 68 Z",
            9.5,
        ),
        # Upper & lower swept wings
        P("M94 70 L88 46 L104 50 L118 76", 9),
        P("M86 98 L72 118 L90 118 L110 104", 9),
        # Iconic bold horizontal runway bar below
        P("M36 148 H156", 12.5),
    ],

    # 37. X half (com.fujifilm.x_half): filmstrip notches + retro camera + 3 wireless signal arcs
    "fujifilm_xhalf": [
        # Filmstrip sprocket holes top & bottom
        P("M36 36 H52 M68 36 H84 M100 36 H116 M132 36 H148", 8.5),
        P("M36 156 H52 M68 156 H84 M100 156 H116 M132 156 H148", 8.5),
        # Retro compact Fujifilm camera on lower-left
        R(32, 84, 78, 52, 10, 9.5),
        C(64, 112, 15, 8.5),
        P("M88 96 H98", 8),
        # 3 wireless transfer signal arcs radiating top-right
        P("M116 82 A20 20 0 0 1 136 102", 9),
        P("M116 64 A38 38 0 0 1 154 102", 9),
        P("M116 48 A54 54 0 0 1 168 100", 9),
    ],

    # 38. zingala (com.chailease.tw.app.android.ccfappcust): interlocking twin curved S/Z petals
    "zingala_tw": [
        # Left ascending curved petal (bottom-left lobe tapering to upper-center fold)
        P("M52 118 V76 C52 50 70 36 96 36 C78 52 74 72 78 96 L52 118 Z", 10),
        # Right descending curved petal (top-right lobe tapering to lower-center fold)
        P("M140 74 V116 C140 142 122 156 96 156 C114 140 118 120 114 96 L140 74 Z", 10),
        # Twin outer embracing arcs creating the interlocking vertical Z-capsule
        P("M96 36 C122 36 140 50 140 74", 10),
        P("M96 156 C70 156 52 142 52 118", 10),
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
