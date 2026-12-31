# patch_voices.py — add narrator voice-gender selector + cast strip to all story HTML files
import re, glob

FILES = [
    "gloria_msparkle_adventure.html",
    "the_bookshop_romance.html",
    "the_pack_bond.html",
    "the_pack_bond_steamy.html",
    "the_bookshop_steamy.html",
    "gloria_spiced_parody.html",
]

CASTS = {
    "gloria_msparkle_adventure.html": "<b>CAST</b> &mdash; GLORIA McSPARKLE: female (you) &middot; PRINCIPAL VON GERMFACE: male &middot; SUSAN: female (mop) &middot; DEPUTY WADDLES: male (duck)",
    "the_bookshop_romance.html": "<b>CAST</b> &mdash; ELIAS HAWTHORNE: male (you) &middot; MAREN ELLIS: female &middot; ODYSSEUS: male (cat)",
    "the_pack_bond.html": "<b>CAST</b> &mdash; CAL VEYRA (you): reader-insert, any gender &middot; KAEV: male (storm-grey alpha) &middot; RAVNA: female &middot; BRON: male &middot; SELLA: female &middot; PIP: male (pup)",
    "the_pack_bond_steamy.html": "<b>CAST</b> &mdash; CAL VEYRA (you): reader-insert, any gender &middot; KAEV: male (storm-grey alpha) &middot; RAVNA: female &middot; BRON: male &middot; SELLA: female &middot; PIP: male (pup). Narration voice below is yours to cast &mdash; switch male/female to match how you hear Cal.",
    "the_bookshop_steamy.html": "<b>CAST</b> &mdash; ELIAS HAWTHORNE: male (you) &middot; MAREN ELLIS: female &middot; ODYSSEUS: male (cat). Switch the narrator voice below to match how you hear Elias.",
    "gloria_spiced_parody.html": "<b>CAST</b> &mdash; GLORIA McSPARKLE: female (you) &middot; HORACE VON GERMFACE: male &middot; DEPUTY WADDLES: male (duck; votes with his whole webbed heart)",
}

VOICE_SELECT = """<select class="ctrl-btn" id="tts-voice" title="Narrator voice gender" onchange="localStorage.setItem('story_voice', this.value)">
        <option value="auto" selected>&#127908; Voice: Auto</option>
        <option value="female">&#128105; Female</option>
        <option value="male">&#127908; Male</option>
      </select>"""

NEW_PICKVOICE = """const FEMALE_RE = /female|woman|zira|jenny|aria|samantha|victoria|allison|ava|susan|kate|serena|tessa|joanna|kendra|amy|emma|ivy|nicole|brie|cora|heera|sonia|libby|natasha|claude|google us english/i;
const MALE_RE = /\\bmale\\b|\\bman\\b|david|mark|guy|daniel|alexander|fred|james|ryan|roger|george|arthur|jason|christopher|eric|steffan|tony|brian|matthew|google uk english male/i;
function voiceGender(v) {
  if (FEMALE_RE.test(v.name)) return "female";
  if (MALE_RE.test(v.name)) return "male";
  return "unknown";
}
function pickVoice() {
  const sel = document.getElementById("tts-voice");
  const want = sel ? sel.value : "auto";
  if (want !== "auto") {
    const cands = ttsVoices.filter(v => voiceGender(v) === want);
    const en = cands.filter(v => /^en/i.test(v.lang));
    if (en.length) return en[0];
    if (cands.length) return cands[0];
  }
  const prefs = [/Google UK English Female/i, /Microsoft Aria/i, /Microsoft Zira/i, /Samantha/i, /en[-_]GB/i, /en[-_]US/i, /en/i];
  for (const p of prefs) {
    const v = ttsVoices.find(v => p.test(v.name) || p.test(v.lang));
    if (v) return v;
  }
  return null;
}
(function () {
  const sel = document.getElementById("tts-voice");
  if (!sel) return;
  const saved = localStorage.getItem("story_voice");
  if (saved) sel.value = saved;
})();"""

CAST_CSS = """
  .cast { margin: 0 0 16px; font-size: .82rem; line-height: 1.7; opacity: .8; border: 1px dashed rgba(140,140,140,.55); border-radius: 8px; padding: 8px 12px; }
"""

for fname in FILES:
    html = open(fname, encoding="utf-8").read()
    n = 0

    # 1) voice select after the speed select
    html, c = re.subn(r'(<select class="ctrl-btn" id="tts-rate"[^>]*>.*?</select>)',
                      lambda m: m.group(1) + "\n      " + VOICE_SELECT, html, count=1, flags=re.S)
    n += c

    # 2) gender-aware pickVoice (+restore saved choice)
    html, c = re.subn(r'function pickVoice\(\) \{.*?\n\}', NEW_PICKVOICE, html, count=1, flags=re.S)
    n += c

    # 3) cast strip inside .main
    cast = CASTS[fname]
    html, c = re.subn(r'<div class="main">',
                      '<div class="main">\n    <div class="cast">' + cast + '</div>', html, count=1)
    n += c

    # 4) cast CSS before </style>
    html, c = re.subn(r'</style>', CAST_CSS + '</style>', html, count=1)
    n += c

    open(fname, "w", encoding="utf-8").write(html)
    print(fname, "patches:", n)
