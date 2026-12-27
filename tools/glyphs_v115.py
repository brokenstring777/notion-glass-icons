"""v1.1.5 custom glyphs: GitHub Issues #11, #12, #13, #14 (59 new icons, 192x192 Notion line style).

Run: python tools/glyphs_v115.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from glyph_prims import P, C, E, D, R, G, T  # noqa: F401

OUT = Path(__file__).resolve().parent.parent / "custom"

I = {
    # ==================== Issue #11 (5) ====================
    # 1. 二柄 (com.diershoubing.erbing): iconic angled game controller w/ D-pad & 4 buttons
    "erbing": [
        P(
            "M56 58 H136 C152 58 164 72 168 96 L172 126 C174 140 162 150 150 144 "
            "L124 126 H68 L42 144 C30 150 18 140 20 126 L24 96 C28 72 40 58 56 58 Z",
            11,
        ),
        P("M62 78 V106 M48 92 H76", 10),
        D(130, 82, 6), D(130, 102, 6), D(120, 92, 6), D(140, 92, 6),
    ],

    # 2. 掌阅 (com.chaozh.iReaderFree): iconic 3 fanned overlapping curved book pages
    "ireader_cn": [
        P("M34 52 L82 32 C90 29 98 34 100 42 L114 140 C115 148 109 155 100 157 L52 166 C44 167 38 161 36 153 L26 64 C25 57 28 54 34 52 Z", 11),
        P("M98 44 L126 36 C134 34 140 40 142 48 L146 134 C146 144 138 152 124 155 L106 157", 10),
        P("M142 54 L158 50 C165 48 170 54 170 62 L166 130 C166 140 158 148 144 150", 10),
    ],

    # 3. biubiu加速器 (com.njh.biubiu): cute peeking rounded blob-cat mascot w/ twin nubs & eyes
    "biubiu_booster": [
        P(
            "M30 152 C28 112 34 78 52 56 C60 46 68 58 76 62 "
            "C90 56 106 56 122 64 C132 52 144 46 150 58 "
            "C162 82 166 116 162 152",
            11,
        ),
        P("M24 152 H168", 11),
        D(74, 106, 10), D(122, 106, 10),
        P("M86 128 Q98 136 110 128", 9),
    ],

    # 4. Jump (com.vgjump.jump): bold slanted JUMP wordmark
    "vgjump": [
        # J
        P("M46 70 L38 116 C36 124 28 126 22 120", 10),
        # U
        P("M64 70 L58 110 C56 124 76 124 78 110 L84 70", 10),
        # M
        P("M96 122 L102 70 L114 102 L130 70 L126 122", 10),
        # P
        P("M142 122 L148 70 H164 C174 70 174 96 160 96 H146", 10),
    ],

    # 5. Olib (com.open_library.app): open book topped by clean 'O' halo
    "olib_app": [
        C(96, 52, 22, 11),
        P("M28 152 V92 C48 84 76 86 96 100 C116 86 144 84 164 92 V152 C144 144 116 146 96 160 C76 146 48 144 28 152 Z", 11),
        P("M96 100 V160", 10),
    ],

    # ==================== Issue #12 (25 new + ncat_film reuse) ====================
    # 6. 大师兄影视 (com.ld.mcy.dk2): Monkey King golden circlet (金箍) framing Play triangle
    "dashixiong_tv": [
        P("M42 132 C24 102 36 56 70 50 C82 48 90 58 96 68 C102 58 110 48 122 50 C156 56 168 102 150 132", 11),
        P("M50 144 Q96 168 142 144", 11),
        P("M82 88 L120 110 L82 132 Z", 11),
    ],

    # 7. 大象 (com.sankuai.xmpp): iconic continuous blue 'm'-elephant w/ curled trunk & eye
    "meituan_daxiang": [
        P(
            "M30 146 V88 C30 62 58 62 58 88 V146 M58 88 C58 58 104 42 128 60 "
            "C146 74 142 106 138 130 C136 146 154 152 162 136",
            12,
        ),
        D(108, 80, 7),
    ],

    # 8. 得间免费小说极速版 (com.chaozh.iReader.dj.speed): bold 间 (door+sun) + top-left speed bolt
    "dejian_novel": [
        P("M34 32 L24 56 H42 L32 76", 9),
        P("M54 46 L68 58 M92 46 H154 V158 L138 152 M56 76 V158", 11),
        R(82, 78, 46, 56, 6, 10),
        P("M82 106 H128", 10),
    ],

    # 9. 电影先生 (me.dyxs.mobile): classy gentleman bowler hat + curled mustache + play dot
    "dyxs_film": [
        P("M54 88 C54 44 138 44 138 88", 11),
        P("M28 88 H164", 12),
        P("M38 130 C48 146 78 146 96 124 C114 146 144 146 154 130 C142 128 134 114 118 114 C106 114 100 120 96 124 C92 120 86 114 74 114 C58 114 50 128 38 130 Z", 10),
    ],

    # 10. 毒舌电影 (com.dsdyC100000V260818.T150253): bold iconic '毒' character
    "dushe_film": [
        P("M46 42 H146 M58 64 H134 M32 86 H160 M96 26 V86", 11),
        P("M60 106 L52 146 H146 L138 106 Z", 10),
        P("M36 126 H156 M96 106 V146 M116 146 L108 164", 10),
    ],

    # 11. 短剧之家 (com.duanju.duanju_app.v2): house roof framing vertical phone play screen
    "duanju_home": [
        P("M26 88 L96 30 L166 88", 12),
        R(54, 72, 84, 92, 14, 11),
        P("M84 100 L116 118 L84 136 Z", 10),
    ],

    # 12. 对讲机 (com.vivo.walkietalkie): handheld walkie-talkie w/ antenna & signal waves
    "vivo_walkietalkie": [
        P("M66 64 V26", 11),
        R(48, 64, 80, 102, 18, 11),
        P("M68 90 H108 M68 110 H108", 10),
        C(88, 138, 12, 10),
        P("M102 36 A26 26 0 0 1 124 54 M118 24 A44 44 0 0 1 148 54", 10),
    ],

    # 13. 光鸭云盘 (com.guangshanyun.pan): real Mi ref — circular duck-head swirl w/ pointed bill
    "guangya_pan": [
        P(
            "M140 84 C140 54 116 36 90 38 C60 40 44 64 46 88 "
            "C48 104 60 112 76 112 H112 C126 112 138 102 140 84 Z",
            11,
        ),
        P("M138 78 L166 78 C162 92 148 98 136 98", 11),
        P("M36 102 C36 136 62 158 96 156 C122 154 142 136 146 112", 11),
        D(104, 74, 8),
    ],

    # 14. 简市场Pure (com.jscz.pure): minimalist shopping bag w/ bold 'P' mark
    "jianshichang_pure": [
        P("M68 62 V48 C68 32 124 32 124 48 V62", 11),
        R(36, 62, 120, 104, 18, 11),
        P("M78 140 V88 H104 C120 88 120 116 104 116 H78", 11),
    ],

    # 15. 京东外卖 (com.jd.waimai): adorable Kazumi-style JD puppy Joy holding delivery box
    "jd_waimai": [
        # Floppy ears + round puppy head
        P("M46 68 C26 78 24 108 42 114 C48 116 52 108 52 96", 10),
        P("M146 68 C166 78 168 108 150 114 C144 116 140 108 140 96", 10),
        P("M48 84 C46 42 70 28 96 28 C122 28 146 42 144 84 C144 106 130 120 96 120 C62 120 48 106 48 84 Z", 10),
        # Cute eyes + oval nose + smile
        D(76, 72, 7), D(116, 72, 7),
        E(96, 86, 8, 5, 8),
        P("M84 98 Q96 108 108 98", 9),
        # Delivery parcel box at bottom
        R(56, 122, 80, 44, 10, 10),
        P("M96 122 V166", 9),
    ],

    # 16. 灵光 (com.antgroup.leopard.android): real Mi ref — sweeping luminous comet wedge
    "ant_lingguang": [
        P("M34 52 C74 36 126 30 156 44 C162 76 140 122 96 158 C94 118 76 80 34 52 Z", 12),
        P("M78 76 C104 68 128 62 148 54", 10),
    ],

    # 17. 蚂蚁阿福 (com.antgroup.aijk.android): real Mi ref — cursive looped 'á.' health ribbon
    "ant_afu": [
        P("M78 30 L64 46", 11),
        P(
            "M120 62 C92 48 52 72 52 112 C52 144 76 160 102 152 "
            "C124 144 134 118 122 104 C112 92 94 102 92 120 "
            "C90 140 112 156 136 150",
            12,
        ),
        C(152, 134, 9, 10),
    ],

    # 18. 美团骑手 (com.sankuai.meituan.dispatch.homebrew): real Mi ref — Meituan kangaroo w/ delivery box
    "meituan_rider": [
        # Kangaroo ears + sleek snout profile facing right
        P("M58 66 L50 32 L78 52 L98 30 L102 58", 10),
        P("M58 66 C42 78 34 104 42 132 M102 58 C126 56 154 64 156 78 C158 90 134 96 112 96", 10),
        D(118, 72, 6),
        # Delivery box held below
        R(72, 108, 78, 52, 10, 10),
        P("M72 128 H150", 10),
    ],

    # 19. 美团星火 (com.meituan.banma.starfire): real iTunes ref — roaring flame w/ castle turret base
    "meituan_starfire": [
        P(
            "M96 24 C100 54 132 76 146 106 C158 134 138 164 96 164 "
            "C54 164 34 134 46 106 C56 84 74 72 80 54 C84 42 88 32 96 24 Z",
            11,
        ),
        P("M68 162 V116 H82 V128 H96 V112 H110 V128 H124 V162", 10),
    ],

    # 20. 密码键盘 (com.kongzue.secretinput): real Mi ref — dark chat bubble w/ 4 dots over keyboard
    "secret_keyboard": [
        P("M44 36 H148 A16 16 0 0 1 164 52 V98 A16 16 0 0 1 148 114 H114 L96 132 L78 114 H44 A16 16 0 0 1 28 98 V52 A16 16 0 0 1 44 36 Z", 11),
        D(62, 75, 7), D(85, 75, 7), D(107, 75, 7), D(130, 75, 7),
        P("M34 148 H56 M70 148 H122 M136 148 H158 M48 164 H144", 10),
    ],

    # 21. 暮光工具箱 (com.twilight.toolsapp): toolbox chest w/ twilight crescent badge
    "twilight_toolbox": [
        P("M70 58 V42 A10 10 0 0 1 80 32 H112 A10 10 0 0 1 122 42 V58", 11),
        R(28, 58, 136, 102, 18, 11),
        P("M108 86 A26 26 0 1 0 124 128 A20 20 0 0 1 108 86 Z", 10),
        D(132, 92, 6),
    ],

    # 22. 暮光视频 (com.quanmai.meiyu.mg.gm): crescent twilight moon cradling a Play triangle
    "muguang_video": [
        P("M118 32 A66 66 0 1 0 156 138 A52 52 0 0 1 118 32 Z", 11),
        P("M108 76 L152 100 L108 124 Z", 11),
    ],

    # 23. 奇妙工具箱 (com.magicalstory.toolbox): real Mi ref — stacked 3-tier rounded toolbox w/ slot
    "qimiao_toolbox": [
        P("M64 42 H128", 11),
        P("M48 64 H144", 11),
        R(32, 84, 128, 76, 18, 11),
        P("M76 116 H116", 12),
    ],

    # 24. 台铃智能 (com.tailg.run.intelligence): real Mi ref — curved triangular shield enclosing 'T'
    "tailg_smart": [
        P("M32 54 Q96 28 160 54 C158 106 134 146 96 168 C58 146 34 106 32 54 Z", 12),
        P("M60 74 H132 M96 74 V134", 12),
    ],

    # 25. 小豆 (com.larus.doubaom): real Mi ref — Kazumi-style peeking chibi girl w/ layered bangs
    "xiaodou_ai": [
        # Fluffy bob crown & cheek-framing side locks (Kazumi proportions)
        P("M32 166 C26 106 42 42 96 42 C150 42 166 106 160 166", 10),
        P("M44 166 C38 134 44 100 58 84 C68 96 80 100 94 74 C106 94 122 104 140 94 C150 112 152 140 146 166", 9.5),
        # Soft plump chibi jawline + wide-set bright oval eyes + tiny smile
        P("M56 144 C68 162 82 168 96 168 C110 168 124 162 136 144", 9.5),
        P("M64 118 Q76 110 86 118 M106 118 Q116 110 128 118", 9),
        E(76, 128, 6.5, 9, 8.5), E(116, 128, 6.5, 9, 8.5),
        P("M89 148 Q96 154 103 148", 8.5),
        # Subtle sparkle accent cleanly off to upper-right
        P("M156 26 Q158 38 170 40 Q158 42 156 54 Q154 42 142 40 Q154 38 156 26 Z", 8),
    ],

    # 26. 小美 (com.meituan.android.beam): real Mi ref — plump rounded undulating double-arch M
    "meituan_xiaomei": [
        P(
            "M30 134 C24 106 38 56 64 56 C82 56 90 76 96 86 "
            "C102 76 110 56 128 56 C154 56 168 106 162 134 "
            "C158 148 140 150 134 136 L126 116 C122 108 112 122 96 122 "
            "C80 122 70 108 66 116 L58 136 C52 150 34 148 30 134 Z",
            11,
        ),
    ],

    # 27. 小强阅读 (com.chyuer.autoscripting): open book w/ bold arched reading halo & bookmark
    "xiaoqiang_read": [
        P("M26 150 V72 C48 62 76 66 96 82 C116 66 144 62 166 72 V150 C144 140 116 144 96 160 C76 144 48 140 26 150 Z", 11),
        P("M96 82 V160", 10),
        P("M50 48 Q96 24 142 48", 11),
        P("M134 68 V106 L124 98 L114 106 V74", 9),
    ],

    # 28. 星影 (com.carmanual.app.main.three): crisp 5-point star enclosing Play triangle
    "xingying_tv": [
        P("M96 24 L117 70 L168 76 L130 111 L140 162 L96 137 L52 162 L62 111 L24 76 L75 70 Z", 11),
        P("M86 84 L116 102 L86 120 Z", 10),
    ],

    # 29. 要知 (com.ruanmei.yaozhi): real Mi ref — crisp airy bold '要知'
    "yaozhi_news": [
        # 要 (left half x=22..90, open spacious strokes)
        P("M26 48 H88 M30 70 H84 V94 H30 Z M48 48 V94 M66 48 V94", 8.5),
        P("M24 114 H90 M54 100 L42 134 L82 148 M72 114 C66 136 52 148 30 154", 8.5),
        # 知 (right half x=104..170)
        P("M116 46 L104 76 M112 66 H136 M102 98 H138 M122 66 C122 114 114 138 102 152 M122 114 L136 140", 8.5),
        R(146, 70, 24, 62, 4, 8.5),
    ],

    # 30. 一起看 (com.tovazingo.ts): real iTunes ref — iconic flame-drop enclosing Play circle
    "yiqikan_tv": [
        P("M96 24 C104 54 152 74 152 116 C152 148 126 168 96 168 C66 168 40 148 40 116 C40 94 52 76 62 66 C64 82 72 86 76 74 C80 56 88 38 96 24 Z", 11),
        P("M86 106 L116 122 L86 138 Z", 10),
    ],

    # ==================== Issue #13 (25 new; ant_afu shared w/ #12) ====================
    # 31. 爱玛出行 (com.adb.useroperation): real Mi ref — circle enclosing interlocking twin 'AA'
    "aima_ride": [
        C(96, 96, 70, 11),
        P("M44 132 L78 58 L112 132 M80 132 L114 58 L148 132", 11),
        P("M56 108 H136", 10),
    ],

    # 32. 北京保障房 (cn.bphc.app.tenant): real Mi ref — 4-petal clover framing central home
    "bj_housing": [
        P("M96 54 A34 34 0 1 0 54 96 A34 34 0 1 0 96 138 A34 34 0 1 0 138 96 A34 34 0 1 0 96 54 Z", 11),
        P("M72 98 L96 76 L120 98 M78 96 V118 H114 V96", 10),
    ],

    # 33. 北京燃气 (com.bjgas.shop): real Mi ref — circular swirling gas flame vortex
    "bj_gas": [
        C(96, 96, 66, 11),
        P("M132 46 C96 42 58 64 58 102 C58 134 86 146 112 134 C132 124 134 94 112 86 C96 80 82 92 86 108", 11),
    ],

    # 34. 北京人社 (com.custy.ggfw_android.developer): real Mi ref — Beihai White Dagoba (白塔)
    "bj_renshe": [
        P("M96 24 V44 M78 44 H114 M72 60 H120", 10),
        P("M72 60 C50 72 44 100 56 118 H136 C148 100 142 72 120 60", 11),
        P("M46 118 H146 M38 138 H154 M28 160 H164", 11),
    ],

    # 35. 北京自来水 (com.watergroup.marketing): real Mi ref — woven water-ripple globe
    "bj_water": [
        C(96, 96, 68, 11),
        P("M44 58 Q96 92 148 58 M34 90 Q96 124 158 90", 10),
        P("M72 162 C68 124 80 96 96 68 C112 96 124 124 120 162", 10),
    ],

    # 36. 北排防汛3.0 (com.wisewater.fangxun_jt): bold water-drop shield over twin flood waves
    "beipai_flood": [
        P("M96 26 C96 26 52 74 52 104 A44 44 0 0 0 140 104 C140 74 96 26 96 26 Z", 11),
        P("M30 148 Q52 134 74 148 T118 148 T162 148", 11),
        P("M46 168 Q71 156 96 168 T146 168", 10),
    ],

    # 37. 北排e通 (com.hanweb.android.bpet): circular water-ring framing bold italic 'e'
    "beipai_etong": [
        C(96, 96, 68, 11),
        P("M132 100 H60 C60 68 128 64 132 96", 11),
        P("M60 100 C60 132 106 136 128 120", 11),
    ],

    # 38. 抖店 (com.ss.android.merchant): storefront awning enclosing iconic Douyin note
    "doudian_shop": [
        P("M30 74 L42 36 H150 L162 74", 11),
        P("M30 74 C30 90 52 90 52 74 C52 90 74 90 74 74 C74 90 96 90 96 74 C96 90 118 90 118 74 C118 90 140 90 140 74 C140 90 162 90 162 74", 10),
        P("M40 86 V158 H152 V86", 11),
        P("M106 96 V134 A14 14 0 1 1 92 120 M106 96 C110 106 118 112 128 112", 10),
    ],

    # 39. 国聘 (com.iguopin.app): bold framed '国' emblem w/ tie/star accent
    "guopin_job": [
        R(34, 34, 124, 124, 18, 12),
        P("M64 66 H128 M68 96 H124 M58 128 H134 M96 66 V128", 11),
        D(118, 114, 7),
    ],

    # 40. 好轻 (com.yunmai.scale): real Mi ref — crisp bold '好轻'
    "yunmai_haoqing": [
        # 好 (left x=24..90)
        P("M42 44 L30 116 L58 136 M54 74 C52 114 44 136 26 150 M24 92 H60", 9),
        P("M66 50 H88 L76 74 V146 L68 138 M60 98 H94", 9),
        # 轻 (right x=104..170)
        P("M106 60 H130 M116 44 L106 106 H128 M118 80 V150 M102 124 L132 114", 9),
        P("M138 54 H166 C160 80 148 94 134 102 M140 72 L168 100 M138 118 H164 M151 118 V146 M134 146 H170", 9),
    ],

    # 41. 冀时办 (com.szjiyun.jsbapp.android): real Mi ref — circular seal framing Great Wall watchtower
    "jishiban": [
        C(96, 96, 70, 11),
        P("M64 82 V58 H78 V68 H96 V58 H114 V68 H128 V58 V82 Z", 10),
        P("M34 128 C64 98 128 98 158 128", 11),
        P("M52 146 Q96 122 140 146", 10),
    ],

    # 42. 京通 (com.bjbdc.jingtong): real Mi ref — Temple of Heaven geometric tiered chevrons + diamond
    "jingtong_bj": [
        P("M42 60 L96 30 L150 60", 12),
        P("M32 96 L96 62 L160 96", 12),
        P("M96 86 L124 106 L96 126 L68 106 Z", 11),
        P("M38 150 L96 128 L154 150", 12),
    ],

    # 43. 乐橙 (com.mm.android.lc): real Mi ref — bold rounded IMOU w/ smiling 'U'
    "imou_lecheng": [
        # I
        P("M30 74 V118", 11),
        # M
        P("M52 118 V86 A11 11 0 0 1 74 86 V118 M74 86 A11 11 0 0 1 96 86 V118", 10),
        # O
        C(122, 96, 17, 10),
        # U
        P("M154 76 V102 A14 14 0 0 0 180 102 V76", 10),
    ],

    # 44. 全免小说 (com.martian.qmbook): crisp bold '全' roof/king over open book
    "quanmian_novel": [
        P("M36 74 L96 28 L156 74", 12),
        P("M64 78 H128 M68 104 H124 M96 78 V130", 11),
        P("M34 148 Q65 132 96 148 Q127 132 158 148", 11),
    ],

    # 45. 热成像相机 (com.example.thermalCamera): thermal camera lens crosshair framing heat flame
    "hikmicro_thermal": [
        C(96, 96, 58, 11),
        P("M96 22 V44 M96 148 V170 M22 96 H44 M148 96 H170", 11),
        P("M96 62 C110 80 120 92 120 108 A24 24 0 0 1 72 108 C72 92 84 80 96 62 Z", 10),
    ],

    # 46. 掌上12333 (com.ylzinfo.chinahrss): real Mi ref — crisp '12333' framed by dynamic orbit swoosh
    "hrss_12333": [
        P("M44 54 C76 34 138 34 158 58 M34 134 C56 158 122 158 156 134", 10),
        # 1
        P("M34 80 L42 72 V118", 9),
        # 2
        P("M58 80 C58 70 78 70 78 82 C78 94 58 104 58 118 H80", 8.5),
        # 3
        P("M94 74 C108 70 112 86 98 94 C114 98 110 118 92 116", 8.5),
        # 3
        P("M122 74 C136 70 140 86 126 94 C142 98 138 118 120 116", 8.5),
        # 3
        P("M148 74 C162 70 166 86 152 94 C168 98 164 118 146 116", 8.5),
    ],

    # 47. 智听 (info.niubai.earaids): real Mi ref — circular ear-ring cradling audio waveform
    "zhiting_ear": [
        P("M132 48 A66 66 0 1 0 154 128", 12),
        P("M58 96 H72 L82 68 L96 124 L110 74 L120 96 H138", 11),
    ],

    # 48. 中油智行 (com.cnpc.kunlunjyk.zyzx): real Mi ref — pointed droplet ring w/ inner diamond core
    "cnpc_zhixing": [
        P("M96 24 C134 52 152 78 152 108 C152 140 128 164 96 164 C64 164 40 140 40 108 C40 78 58 52 96 24 Z", 11),
        C(96, 108, 26, 11),
        P("M96 164 L114 172", 10),
    ],

    # 49. BiliSave (com.bilisave.app): cute Bili TV w/ twin antennae & download arrow
    "bilisave": [
        P("M64 32 L82 54 M128 32 L110 54", 11),
        R(30, 54, 132, 104, 22, 11),
        P("M96 78 V130 M74 110 L96 132 L118 110", 11),
    ],

    # 50. Hearmoon (com.media.hearmoon): real Play ref — stylized ear curve + twin wave arcs
    "hearmoon": [
        P("M68 62 C68 30 124 30 124 68 C124 94 102 104 98 124 C94 146 72 158 60 144", 12),
        P("M88 64 C104 64 104 88 86 92", 10),
        P("M144 58 A48 48 0 0 1 144 128", 10),
    ],

    # 51. JJ20 (com.jfjsanctuary.start): real Mi ref — slanted stylized JJ20 badge
    "jj20_app": [
        P("M52 54 L42 126 C40 138 26 140 22 130", 11),
        P("M86 54 L76 126 C74 138 60 140 56 130", 11),
        P("M106 66 C110 52 134 54 130 72 C126 88 102 106 98 128 H128", 10),
        E(154, 92, 16, 36, 10),
        P("M24 92 H168", 9),
    ],

    # 52. JJLin (com.jjlin.app.client): real Mi ref — crowned shield enclosing bold '林'
    "jjlin_app": [
        P("M64 46 L74 28 L96 42 L118 28 L128 46", 10),
        P("M42 54 H150 V110 C150 140 126 158 96 168 C66 158 42 140 42 110 Z", 11),
        # 林 (twin stylized trees)
        P("M64 88 H88 M76 72 V132 M76 94 L62 122 M104 88 H128 M116 72 V132 M116 94 L130 122", 9),
    ],

    # 53. Playback Mic (eu.timetools.playbackmic): real Play ref — mic on U-stand + speaker waves
    "playback_mic": [
        R(44, 34, 38, 72, 19, 11),
        P("M30 84 A33 33 0 0 0 96 84 M63 118 V146 M44 146 H82", 11),
        P("M116 110 L146 92 V146 L116 128 Z", 10),
        P("M160 104 A24 24 0 0 1 160 134", 10),
    ],

    # 54. TRAE (com.bytedance.trae.cn): real Mi ref — exact iconic blocky visor frame w/ bottom-left notch & 2 diamond eyes
    "trae_cn": [
        P("M30 48 H162 V142 H64 V116 H30 Z", 12),
        P("M76 80 L88 94 L76 108 L64 94 Z", 10),
        P("M124 80 L136 94 L124 108 L112 94 Z", 10),
    ],

    # 55. UHikCamera (com.uhikcamera.usbcamera): USB camera body + lens ring + USB plug tail
    "uhik_camera": [
        R(32, 34, 128, 92, 20, 11),
        C(96, 80, 26, 11),
        D(138, 54, 6),
        P("M96 126 V154 M78 154 H114 M86 154 V168 M106 154 V168", 10),
    ],

    # ==================== Issue #14 (4) ====================
    # 56. 极光 (com.wonderustech.aurora): flowing aurora ribbon waves over mountain peaks
    "aurora_wonder": [
        P("M28 148 L66 94 L94 128 L124 88 L164 148 Z", 11),
        P("M32 68 C58 34 94 74 124 44 C140 28 156 32 164 46", 11),
        P("M48 86 C74 58 106 90 136 62", 10),
    ],

    # 57. 派对之星 (com.xd.fp.ad): real iTunes ref — vibrant tilted 5-point party star w/ comet trails
    "flash_party": [
        P("M108 26 L124 68 L168 72 L134 100 L146 144 L108 120 L70 144 L82 100 L48 72 L92 68 Z", 11),
        P("M24 162 L62 126 M24 134 L48 110", 10),
    ],

    # 58. 奇葩战斗家 (com.modx.daluandou): real iTunes ref — Kazumi-style cheeky chibi fighter w/ goggles, spiky hair & grin
    "qipa_battle": [
        # Helmet crown + round goggles perched on brow
        P("M40 94 C36 48 62 28 96 28 C130 28 156 48 152 94", 10),
        C(72, 62, 16, 9.5), C(120, 62, 16, 9.5),
        P("M88 62 H104", 9.5),
        # Cute ears + pointed spiky side bangs + soft chibi chin
        P("M42 106 C28 106 28 128 44 128 M150 106 C164 106 164 128 148 128", 9),
        P("M42 94 L62 84 L74 100 L96 82 L116 100 L132 84 L150 94", 9),
        P("M46 116 C52 150 70 166 96 166 C122 166 140 150 146 116", 9.5),
        # Expressive wide eyes + cheeky open battle grin
        E(74, 120, 6.5, 9, 8.5), E(118, 120, 6.5, 9, 8.5),
        P("M78 138 H114 C112 154 80 154 78 138 Z", 8.5),
    ],

    # 59. 香肠派对 (com.sofunny.Sausage): real iTunes ref — adorable Kazumi-style sausage mascot w/ helmet
    "sausage_man": [
        # Iconic capsule sausage body/head
        P("M56 68 C56 36 136 36 136 68 V142 C136 162 118 168 96 168 C74 168 56 162 56 142 Z", 11),
        # Cute tactical helmet rim across forehead
        P("M46 68 Q96 54 146 68", 11),
        # Wide-set cute dot eyes + cheeky tiny open mouth
        D(78, 96, 7), D(114, 96, 7),
        P("M88 114 Q96 122 104 114", 9),
        # Stubby little arms waving at sides
        P("M56 124 L32 114 M136 124 L160 114", 10),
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
