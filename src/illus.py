"""Original category illustrations (inline SVG, 320x160)."""

def _star(x, y, s=1.0, fill="#ffc85a"):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0-10 2.6-2.6 10 0 2.6 2.6 0 10-2.6 2.6-10 0-2.6-2.6z" fill="{fill}"/>')

S = {
"assistants": '''<rect x="62" y="30" width="124" height="62" rx="18" fill="{M}"/><path d="M84 90l-10 22 30-20z" fill="{M}"/>
<circle cx="100" cy="61" r="7" fill="#fff"/><circle cx="124" cy="61" r="7" fill="#fff"/><circle cx="148" cy="61" r="7" fill="#fff"/>
<rect x="146" y="76" width="118" height="54" rx="16" fill="#fff"/><path d="M244 128l14 16-34-16z" fill="#fff"/>
<rect x="164" y="93" width="80" height="8" rx="4" fill="{L2}"/><rect x="164" y="108" width="52" height="8" rx="4" fill="{L2}"/>''',
"research": '''<rect x="86" y="24" width="104" height="116" rx="10" fill="#fff"/>
<rect x="102" y="44" width="70" height="8" rx="4" fill="{M}"/><rect x="102" y="62" width="62" height="7" rx="3.5" fill="{L2}"/><rect x="102" y="77" width="70" height="7" rx="3.5" fill="{L2}"/><rect x="102" y="92" width="48" height="7" rx="3.5" fill="{L2}"/><rect x="102" y="107" width="58" height="7" rx="3.5" fill="{L2}"/>
<circle cx="200" cy="90" r="32" fill="#fff" fill-opacity=".55" stroke="{D}" stroke-width="9"/><path d="M224 114l28 28" stroke="{D}" stroke-width="13" stroke-linecap="round"/>''',
"slides": '''<rect x="76" y="22" width="168" height="100" rx="10" fill="#fff" stroke="{D}" stroke-width="4"/>
<rect x="98" y="38" width="74" height="9" rx="4.5" fill="{L2}"/>
<rect x="108" y="78" width="22" height="30" rx="3" fill="{M}"/><rect x="140" y="62" width="22" height="46" rx="3" fill="#ff7a6b"/><rect x="172" y="50" width="22" height="58" rx="3" fill="#ffc85a"/><rect x="204" y="70" width="22" height="38" rx="3" fill="{D}"/>
<path d="M160 122v22M132 146h56" stroke="{D}" stroke-width="6" stroke-linecap="round"/>''',
"productivity": '''<rect x="62" y="28" width="124" height="110" rx="12" fill="#fff"/><path d="M62 40a12 12 0 0 1 12-12h100a12 12 0 0 1 12 12v18H62z" fill="{M}"/>
<rect x="88" y="18" width="9" height="20" rx="4.5" fill="{D}"/><rect x="151" y="18" width="9" height="20" rx="4.5" fill="{D}"/>
<rect x="80" y="72" width="14" height="14" rx="4" fill="{L2}"/><path d="M83 79l3 3 6-6" stroke="{D}" stroke-width="2.6" fill="none" stroke-linecap="round"/><rect x="102" y="75" width="64" height="8" rx="4" fill="{L2}"/>
<rect x="80" y="96" width="14" height="14" rx="4" fill="{L2}"/><path d="M83 103l3 3 6-6" stroke="{D}" stroke-width="2.6" fill="none" stroke-linecap="round"/><rect x="102" y="99" width="50" height="8" rx="4" fill="{L2}"/>
<rect x="80" y="120" width="14" height="14" rx="4" fill="{L2}"/><rect x="102" y="123" width="58" height="8" rx="4" fill="{L2}"/>
<circle cx="224" cy="98" r="36" fill="#fff" stroke="{M}" stroke-width="7"/><path d="M224 98V76M224 98h17" stroke="{D}" stroke-width="5" stroke-linecap="round"/>''',
"meetings": '''<rect x="66" y="22" width="188" height="108" rx="10" fill="{D}"/><rect x="74" y="30" width="172" height="92" rx="6" fill="#fff"/><rect x="46" y="130" width="228" height="12" rx="6" fill="{D}"/>
<rect x="82" y="38" width="76" height="38" rx="6" fill="{L2}"/><rect x="162" y="38" width="76" height="38" rx="6" fill="{L2}"/><rect x="82" y="80" width="76" height="36" rx="6" fill="{L2}"/><rect x="162" y="80" width="76" height="36" rx="6" fill="{L2}"/>
<circle cx="120" cy="52" r="8" fill="{M}"/><path d="M106 76a14 10 0 0 1 28 0z" fill="{M}"/><circle cx="200" cy="52" r="8" fill="#ff7a6b"/><path d="M186 76a14 10 0 0 1 28 0z" fill="#ff7a6b"/>
<circle cx="120" cy="93" r="8" fill="#ffc85a"/><path d="M106 116a14 10 0 0 1 28 0z" fill="#ffc85a"/><circle cx="200" cy="93" r="8" fill="{D}"/><path d="M186 116a14 10 0 0 1 28 0z" fill="{D}"/>''',
"writing": '''<g transform="rotate(-6 140 84)"><rect x="84" y="22" width="112" height="124" rx="8" fill="#fff"/>
<rect x="100" y="42" width="66" height="9" rx="4.5" fill="{M}"/><rect x="100" y="62" width="80" height="7" rx="3.5" fill="{L2}"/><rect x="100" y="77" width="72" height="7" rx="3.5" fill="{L2}"/><rect x="100" y="92" width="80" height="7" rx="3.5" fill="{L2}"/><rect x="100" y="107" width="44" height="7" rx="3.5" fill="{L2}"/></g>
<g transform="rotate(32 222 84)"><rect x="212" y="18" width="20" height="104" rx="5" fill="{M}"/><rect x="212" y="18" width="20" height="18" rx="5" fill="{D}"/><path d="M212 122l10 20 10-20z" fill="#ffc85a"/><path d="M219 136l3 6 3-6z" fill="{D}"/></g>''',
"websites": '''<rect x="56" y="22" width="208" height="122" rx="10" fill="#fff"/><path d="M56 32a10 10 0 0 1 10-10h188a10 10 0 0 1 10 10v12H56z" fill="{D}"/>
<circle cx="70" cy="33" r="3.5" fill="#ff7a6b"/><circle cx="81" cy="33" r="3.5" fill="#ffc85a"/><circle cx="92" cy="33" r="3.5" fill="#5dcaa5"/>
<rect x="70" y="54" width="180" height="40" rx="6" fill="{M}"/><rect x="86" y="64" width="84" height="8" rx="4" fill="#fff" fill-opacity=".85"/><rect x="86" y="78" width="38" height="9" rx="4.5" fill="#ffc85a"/>
<rect x="70" y="102" width="54" height="32" rx="6" fill="{L2}"/><rect x="133" y="102" width="54" height="32" rx="6" fill="{L2}"/><rect x="196" y="102" width="54" height="32" rx="6" fill="{L2}"/>''',
"apps": '''<rect x="116" y="12" width="88" height="138" rx="16" fill="{D}"/><rect x="124" y="24" width="72" height="114" rx="9" fill="#fff"/>
<rect x="134" y="36" width="16" height="16" rx="5" fill="{M}"/><rect x="153" y="36" width="16" height="16" rx="5" fill="#ff7a6b"/><rect x="172" y="36" width="16" height="16" rx="5" fill="#ffc85a"/>
<rect x="134" y="57" width="16" height="16" rx="5" fill="#ffc85a"/><rect x="153" y="57" width="16" height="16" rx="5" fill="{L2}"/><rect x="172" y="57" width="16" height="16" rx="5" fill="{M}"/>
<rect x="134" y="78" width="16" height="16" rx="5" fill="{L2}"/><rect x="153" y="78" width="16" height="16" rx="5" fill="{M}"/><rect x="172" y="78" width="16" height="16" rx="5" fill="#ff7a6b"/>
<rect x="136" y="112" width="48" height="13" rx="6.5" fill="{M}"/>
<path d="M228 126l32-58" stroke="{D}" stroke-width="7" stroke-linecap="round"/>''',
"coding": '''<rect x="56" y="24" width="208" height="116" rx="10" fill="#1b2a30"/><circle cx="72" cy="38" r="3.5" fill="#ff7a6b"/><circle cx="83" cy="38" r="3.5" fill="#ffc85a"/><circle cx="94" cy="38" r="3.5" fill="#5dcaa5"/>
<rect x="74" y="56" width="34" height="8" rx="4" fill="#ff7a6b"/><rect x="114" y="56" width="64" height="8" rx="4" fill="#ffc85a"/>
<rect x="90" y="72" width="76" height="8" rx="4" fill="{L2}"/><rect x="90" y="88" width="52" height="8" rx="4" fill="#fff" fill-opacity=".7"/><rect x="148" y="88" width="40" height="8" rx="4" fill="{L2}"/>
<rect x="74" y="104" width="28" height="8" rx="4" fill="#ff7a6b"/><rect x="74" y="120" width="56" height="8" rx="4" fill="#ffc85a"/>
<circle cx="246" cy="126" r="26" fill="{M}"/><path d="M236 116l-9 10 9 10M256 116l9 10-9 10M249 112l-6 28" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>''',
"images": '''<rect x="76" y="22" width="168" height="116" rx="10" fill="#fff"/><rect x="88" y="34" width="144" height="92" rx="6" fill="{L2}"/>
<circle cx="200" cy="60" r="13" fill="#ffc85a"/><path d="M88 126l46-52 32 34 22-20 44 38z" fill="{M}"/><path d="M88 126l46-52 22 52z" fill="{D}" fill-opacity=".45"/>
<g transform="rotate(-35 256 118)"><rect x="250" y="80" width="11" height="48" rx="5" fill="{D}"/><path d="M248 128h15l-2 16a5.5 5.5 0 0 1-11 0z" fill="#ff7a6b"/></g>''',
"design": '''<circle cx="128" cy="78" r="46" fill="{M}" fill-opacity=".92"/><rect x="150" y="44" width="80" height="80" rx="14" fill="#ffc85a" fill-opacity=".92"/><path d="M116 142l44-74 44 74z" fill="#ff7a6b" fill-opacity=".88"/>''',
"video": '''<rect x="84" y="62" width="152" height="84" rx="8" fill="{D}"/>
<g transform="rotate(-10 84 60)"><rect x="84" y="36" width="152" height="22" rx="5" fill="#fff"/><path d="M98 36h16l-10 22H88zM134 36h16l-10 22h-16zM170 36h16l-10 22h-16zM206 36h16l-10 22h-16z" fill="{D}"/></g>
<circle cx="160" cy="104" r="25" fill="#fff"/><path d="M152 92l22 12-22 12z" fill="#ff7a6b"/>''',
"video-edit": '''<rect x="46" y="34" width="228" height="104" rx="10" fill="#fff"/>
<rect x="60" y="52" width="92" height="20" rx="5" fill="{M}"/><rect x="158" y="52" width="64" height="20" rx="5" fill="#ff7a6b"/>
<rect x="60" y="80" width="52" height="20" rx="5" fill="#ffc85a"/><rect x="118" y="80" width="140" height="20" rx="5" fill="{L2}"/>
<rect x="60" y="108" width="150" height="18" rx="5" fill="{M}" fill-opacity=".45"/>
<rect x="176" y="44" width="4" height="88" rx="2" fill="{D}"/><circle cx="178" cy="44" r="8" fill="{D}"/>''',
"audio": None,
"automation": '''<path d="M110 80C150 80 150 46 190 46M110 80c40 0 40 36 80 36" stroke="{D}" stroke-width="4" fill="none" stroke-dasharray="2 7" stroke-linecap="round"/>
<rect x="44" y="58" width="68" height="44" rx="11" fill="#fff"/><circle cx="64" cy="80" r="9" fill="{M}"/><rect x="78" y="76" width="24" height="8" rx="4" fill="{L2}"/>
<rect x="190" y="24" width="80" height="44" rx="11" fill="#fff"/><circle cx="210" cy="46" r="9" fill="#ff7a6b"/><rect x="224" y="42" width="34" height="8" rx="4" fill="{L2}"/>
<rect x="190" y="94" width="80" height="44" rx="11" fill="#fff"/><circle cx="210" cy="116" r="9" fill="#ffc85a"/><rect x="224" y="112" width="34" height="8" rx="4" fill="{L2}"/>
<circle cx="150" cy="80" r="20" fill="#ffc85a"/><path d="M153 66l-11 16h9l-4 14 13-18h-9l4-12z" fill="{D}"/>''',
"learning": '''<rect x="78" y="114" width="160" height="22" rx="5" fill="{M}"/><rect x="88" y="94" width="142" height="20" rx="5" fill="#ff7a6b"/><rect x="82" y="76" width="152" height="18" rx="5" fill="#ffc85a"/>
<rect x="90" y="120" width="40" height="5" rx="2.5" fill="#fff" fill-opacity=".7"/>
<path d="M104 44l56-22 56 22-56 22z" fill="{D}"/><path d="M130 52v14c18 12 42 12 60 0V52l-30 12z" fill="{D}"/>
<path d="M208 48v22" stroke="#ffc85a" stroke-width="3"/><circle cx="208" cy="72" r="4.5" fill="#ffc85a"/>''',
}
_bars = [20, 36, 58, 40, 76, 52, 92, 64, 44, 72, 38, 56, 28, 18]
S["audio"] = "".join(
    f'<rect x="{58 + i * 14}" y="{80 - h / 2}" width="8" height="{h}" rx="4" fill="{"{M}" if i % 3 else "#ff7a6b"}"/>' for i, h in enumerate(_bars)
) + '<circle cx="258" cy="120" r="11" fill="{D}"/><rect x="264" y="58" width="5" height="62" rx="2.5" fill="{D}"/><path d="M269 60c16 4 16 16 10 26" stroke="{D}" stroke-width="5" fill="none" stroke-linecap="round"/>'

STARS = {"assistants": [(270, 34, 1), (44, 128, .7)], "research": [(250, 40, 1)], "slides": [(270, 36, .9)],
         "productivity": [(268, 40, .9)], "meetings": [(280, 24, .8)], "writing": [(66, 40, .9)], "websites": [(282, 128, .8)],
         "apps": [(262, 64, 1.1), (90, 50, .7)], "coding": [(286, 40, .8)], "images": [(60, 40, .9)], "design": [(254, 36, 1), (82, 132, .7)],
         "video": [(258, 50, 1)], "video-edit": [(288, 28, .8)], "audio": [(50, 40, .9)], "automation": [(150, 136, .7)], "learning": [(242, 34, 1)]}

def illus(cid, h, cls="ill"):
    M = f"hsl({h} 58% 46%)"; D = f"hsl({h} 55% 28%)"; L = f"hsl({h} 85% 93%)"; L2 = f"hsl({h} 72% 84%)"
    body = S[cid].replace("{M}", M).replace("{D}", D).replace("{L2}", L2)
    stars = "".join(_star(x, y, s) for x, y, s in STARS.get(cid, []))
    return (f'<svg class="{cls}" viewBox="0 0 320 160" aria-hidden="true" preserveAspectRatio="xMidYMid slice">'
            f'<rect width="320" height="160" fill="{L}"/><circle cx="300" cy="150" r="60" fill="{L2}" fill-opacity=".55"/><circle cx="14" cy="10" r="44" fill="{L2}" fill-opacity=".45"/>'
            f'{body}{stars}</svg>')
