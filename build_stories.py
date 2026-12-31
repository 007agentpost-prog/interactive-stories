# build_stories.py — generator for four interactive stories
import json, sys

def build_file(fname, title, subtitle, badges_html, css_bg, header_css, main_css, extra_css,
               storage_key, story, footer):
    story_js = json.dumps(story, ensure_ascii=False, indent=1)
    html = TEMPLATE.replace("__TITLE__", title).replace("__SUBTITLE__", subtitle)
    html = html.replace("__BADGES__", badges_html)
    html = html.replace("__FONT__", css_bg["font"])
    html = html.replace("__BODY_BG__", css_bg["body_bg"])
    html = html.replace("__COLOR__", css_bg["color"])
    html = html.replace("__BOOK_BG__", css_bg["book_bg"])
    html = html.replace("__RADIUS__", css_bg["radius"])
    html = html.replace("__SHADOW__", css_bg["shadow"])
    html = html.replace("__BORDER__", css_bg["border"])
    html = html.replace("__TEXT_COLOR__", css_bg.get("text", css_bg["color"]))
    html = html.replace("__HEADER_CSS__", header_css)
    html = html.replace("__MAIN_CSS__", main_css)
    html = html.replace("__EXTRA_CSS__", extra_css)
    html = html.replace("__STORAGE_KEY__", storage_key)
    html = html.replace("__STORY__", story_js)
    html = html.replace("__FOOTER__", footer)
    html = html.replace("__ACCENT2__", css_bg.get("accent2", "#d9a648"))
    with open(fname, "w", encoding="utf-8") as f:
        f.write(html)
    print(fname, len(html), "bytes")

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: __FONT__;
    background: __BODY_BG__;
    min-height: 100vh; color: __TEXT_COLOR__; padding: 24px 12px 60px;
  }
  .book {
    max-width: 680px; margin: 0 auto; background: __BOOK_BG__; border-radius: __RADIUS__;
    box-shadow: __SHADOW__; overflow: hidden; border: 1px solid __BORDER__;
  }
__HEADER_CSS__
__MAIN_CSS__
__EXTRA_CSS__
</style>
</head>
<body>

<div class="book">
  <header>
    <h1>__TITLE__</h1>
    <div class="subtitle">__SUBTITLE__</div>
    <div class="badges">
__BADGES__
    </div>
  </header>

  <div class="main">
    <div class="chapter-tag" id="chapter-tag">Loading...</div>
    <div class="narrator" id="narrator"></div>
    <div class="story-text" id="story-text"></div>
    <div class="choices" id="choices"></div>

    <div class="controls">
      <button class="ctrl-btn" id="undo-btn" disabled>&#8617; Undo</button>
      <span class="path-count" id="path-count">Choices made: 0</span>
      <button class="ctrl-btn" id="endings-btn">&#127942; Endings</button>
      <button class="ctrl-btn" id="tts-btn" title="Read this page aloud">&#128266; Narrate</button>
      <button class="ctrl-btn" id="tts-auto-btn" title="Automatically narrate each new chapter">&#128226; Auto: OFF</button>
      <select class="ctrl-btn" id="tts-rate" title="Narration speed">
        <option value="0.8">&#128034; Slow</option>
        <option value="0.95" selected>&#128578; Normal</option>
        <option value="1.25">&#128007; Fast</option>
      </select>
    </div>

    <div class="endings-drawer" id="endings-drawer"></div>
  </div>

  <div class="footer-note">
    __FOOTER__
  </div>
</div>

<script>
const STORAGE_KEY = "__STORAGE_KEY__";
const STORY = __STORY__;

const ENDING_IDS = Object.keys(STORY).filter(k => STORY[k].ending);

let current = "start";
let history = [];
let choicesMade = 0;

function foundEndings() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"); }
  catch(e) { return []; }
}
function saveEnding(id) {
  const f = foundEndings();
  if (!f.includes(id)) { f.push(id); localStorage.setItem(STORAGE_KEY, JSON.stringify(f)); }
}

function render(id) {
  const node = STORY[id];
  if (!node) { console.error("Missing node", id); return; }
  current = id;

  document.getElementById("chapter-tag").textContent = node.chapter;
  document.getElementById("chapter-tag").className = "chapter-tag" + (node.ending ? " ending" : "");
  document.getElementById("narrator").textContent = node.narrator || "";
  document.getElementById("story-text").textContent = node.text;

  const box = document.getElementById("choices");
  box.innerHTML = "";
  node.choices.forEach(ch => {
    const btn = document.createElement("button");
    btn.className = "choice-btn";
    btn.textContent = ch.label;
    btn.onclick = () => {
      history.push(current);
      choicesMade++;
      if (STORY[ch.next].ending) saveEnding(ch.next);
      render(ch.next);
    };
    box.appendChild(btn);
  });

  document.getElementById("path-count").textContent = "Choices made: " + choicesMade;
  document.getElementById("undo-btn").disabled = history.length === 0;
  document.getElementById("endings-badge").textContent = foundEndings().length + " / " + ENDING_IDS.length + " endings";
  renderEndingsDrawer();
  window.scrollTo({top: 0, behavior: "smooth"});
  if (autoNarrate) setTimeout(() => speakScene(id), 400);
}

function renderEndingsDrawer() {
  const found = foundEndings();
  const d = document.getElementById("endings-drawer");
  d.innerHTML = "<b>YOUR ENDING COLLECTION</b><br>" + ENDING_IDS.map(id => {
    const got = found.includes(id);
    const name = got ? STORY[id].ending : "??? (secret)";
    return '<span class="ending-chip ' + (got ? "found" : "unfound") + '">' + name + "</span>";
  }).join("");
}

document.getElementById("undo-btn").onclick = () => {
  if (!history.length) return;
  const prev = history.pop();
  choicesMade = Math.max(0, choicesMade - 1);
  render(prev);
};
document.getElementById("endings-btn").onclick = () => {
  document.getElementById("endings-drawer").classList.toggle("open");
};

/* ---------- Text-to-Speech ---------- */
const ttsEnabled = ("speechSynthesis" in window);
let autoNarrate = false;
let ttsVoices = [];

function loadVoices() {
  if (ttsEnabled) ttsVoices = speechSynthesis.getVoices();
}
if (ttsEnabled) {
  loadVoices();
  speechSynthesis.onvoiceschanged = loadVoices;
}

function pickVoice() {
  const prefs = [/Google UK English Female/i, /Microsoft Aria/i, /Microsoft Zira/i, /Samantha/i, /en[-_]GB/i, /en[-_]US/i, /en/i];
  for (const p of prefs) {
    const v = ttsVoices.find(v => p.test(v.name) || p.test(v.lang));
    if (v) return v;
  }
  return null;
}

function speakScene(id) {
  if (!ttsEnabled || !("SpeechSynthesisUtterance" in window)) return;
  speechSynthesis.cancel();
  const node = STORY[id];
  const parts = [];
  if (node.ending) parts.push("\u2b50 " + node.ending);
  if (node.narrator) parts.push(node.narrator);
  parts.push(node.text);
  const utter = new SpeechSynthesisUtterance(parts.filter(Boolean).join(". "));
  const v = pickVoice();
  if (v) utter.voice = v;
  utter.rate = parseFloat(document.getElementById("tts-rate").value);
  utter.pitch = 1.05;
  speechSynthesis.speak(utter);
}

function stopSpeech() {
  if (ttsEnabled) speechSynthesis.cancel();
}

const ttsBtn = document.getElementById("tts-btn");
ttsBtn.onclick = () => {
  if (!ttsEnabled) { ttsBtn.textContent = "\U0001f507 No TTS"; return; }
  if (speechSynthesis.speaking) { stopSpeech(); ttsBtn.textContent = "\U0001f50a Narrate"; }
  else { speakScene(current); ttsBtn.textContent = "\u23f9 Stop"; setTimeout(() => { ttsBtn.textContent = "\U0001f50a Narrate"; }, 400); }
};
document.getElementById("tts-auto-btn").onclick = function () {
  autoNarrate = !autoNarrate;
  this.textContent = autoNarrate ? "\U0001f4e2 Auto: ON" : "\U0001f4e2 Auto: OFF";
  this.style.background = autoNarrate ? "__ACCENT2__" : "";
  if (!autoNarrate) stopSpeech(); else speakScene(current);
};
if (!ttsEnabled) ttsBtn.style.display = "none";

render("start");
</script>
</body>
</html>
"""

# ---------- THE PACK BOND: one human, five wolves ----------

ww_css_bg = {
    'font': "'Segoe UI', Georgia, serif",
    'body_bg': "linear-gradient(165deg, #12100e 0%, #1e1a2e 50%, #2b1d3a 100%)",
    'color': "#e8e0f0",
    'book_bg': "#17131f", 'radius': "16px", 'text': "#e8e0f0",
    'shadow': "0 20px 60px rgba(0,0,0,.7)", 'border': "#3d3352",
    'accent2': "#7c5cbf",
}

ww_header = """  header { background: linear-gradient(150deg, #1e1a2e, #3a2450); color: #e8e0f0; text-align: center; padding: 40px 24px 30px; border-bottom: 4px solid #7c5cbf; }
  header h1 { font-size: 2.1rem; font-weight: 700; letter-spacing: 1px; line-height: 1.2; }
  header .subtitle { margin-top: 10px; font-size: .95rem; opacity: .85; font-style: italic; }
  .badges { margin-top: 16px; display: flex; gap: 8px; justify-content: center; flex-wrap: wrap; }
  .badge { font-size: .78rem; padding: 4px 12px; border-radius: 20px; background: rgba(255,255,255,.08); border: 1px solid rgba(124,92,191,.5); }
  .badge.gold { background: #7c5cbf; color: #fff; border-color: #a58ae0; font-weight: bold; }"""

ww_main = """  .main { padding: 28px 30px 20px; }
  .chapter-tag { display: inline-block; font-weight: bold; letter-spacing: 1px; text-transform: uppercase; font-size: .85rem; color: #b79aec; border-bottom: 2px solid #7c5cbf; padding-bottom: 4px; margin-bottom: 18px; }
  .chapter-tag.ending { color: #e0c568; border-color: #e0c568; }
  .narrator { font-style: italic; font-size: 1.08rem; color: #c9b8e8; line-height: 1.65; margin-bottom: 16px; border-left: 3px solid #7c5cbf; padding-left: 14px; }
  .story-text { font-size: 1.05rem; line-height: 1.8; margin-bottom: 26px; }
  .choices { display: flex; flex-direction: column; gap: 12px; margin-bottom: 24px; }
  .choice-btn {
    font-family: inherit; font-size: .98rem; text-align: left;
    padding: 14px 18px; background: #221c31; border: 1px solid #3d3352; border-left: 4px solid #7c5cbf;
    border-radius: 8px; cursor: pointer; color: #e8e0f0; transition: all .18s ease;
  }
  .choice-btn:hover { background: #7c5cbf; color: #fff; transform: translateX(6px); }
  .controls { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; border-top: 1px solid #3d3352; padding-top: 16px; }
  .ctrl-btn {
    font-family: inherit; font-size: .88rem; padding: 7px 14px; background: #221c31;
    border: 1px solid #3d3352; border-radius: 20px; cursor: pointer; color: #c9b8e8; transition: background .15s;
  }
  .ctrl-btn:hover { background: #2e2742; }
  .ctrl-btn:disabled { opacity: .45; cursor: default; }
  .path-count { font-size: .85rem; color: #8a7ba8; font-style: italic; }
  .endings-drawer { display: none; margin-top: 16px; padding: 14px; background: #1e1a2e; border: 1px dashed #3d3352; border-radius: 10px; font-size: .88rem; line-height: 2.1; }
  .endings-drawer.open { display: block; }
  .ending-chip { display: inline-block; padding: 3px 10px; border-radius: 14px; margin: 2px 4px 2px 0; font-size: .8rem; }
  .ending-chip.found { background: #7c5cbf; color: #fff; }
  .ending-chip.unfound { background: #221c31; color: #6a5d85; }
  .footer-note { text-align: center; font-size: .8rem; font-style: italic; color: #8a7ba8; padding: 0 16px 22px; }"""

ww_story = {
 "start": {
  "chapter": "Chapter 1: The Rejection",
  "narrator": "You are CAL VEYRA, twenty-three, wolfless by blood and alone by choice — until the night the moon rises and five pairs of eyes find you in the treeline.",
  "text": "The Silverfang Pack rejected you at the gate last winter. 'No wolf-blood,' they said, 'no place in the pack.' So you walked into the mountains with a backpack and a knife you didn't know how to sharpen. Tonight, something is different. The air tastes like static. Your heartbeat is a drum you didn't choose. And in the clearing ahead, five enormous wolves watch you from the dark — silver, black, rust, white, and one the color of storm clouds. The storm-grey one steps forward and a voice, deep and warm, speaks directly into your mind: 'There you are, little ember. We have been waiting for you.'",
  "choices": [
   {"label": "Run. Into the trees. Away from the voice.", "next": "run"},
   {"label": "Stand your ground and answer the voice out loud.", "next": "stand"},
   {"label": "Drop your pack, kneel, and bare your neck like the old stories say.", "next": "kneel"}
  ]
 },
 "run": {
  "chapter": "Chapter 2: The Forest Slows Down for You",
  "narrator": "You run. The forest, however, has opinions.",
  "text": "You sprint into the black pines, branches whipping your face — and every root seems to rise to trip you, every shadow seems to close a step behind you. Not to hurt you. To herd you. After a mile, exhausted, you trip over nothing and land hard in the leaves. Five lantern-eyes surround you. The storm-grey wolf lies down in front of you, chin on paws, the picture of patient disappointment. 'We are not the Silverfangs,' the voice says in your mind, gentler now. 'We do not reject. That is the first thing you will learn, and possibly the hardest.' Behind him, the rust-furred she-wolf huffs. 'He was going to run either way. I said so. I am always right.' 'You are always loud,' says the black one. 'That is the same thing,' says the rust one, who is the she-wolf.",
  "choices": [
   {"label": "'Teach me, then. Whatever that is.'", "next": "bond_offer"},
   {"label": "'Why me? I have no wolf-blood. You should reject me too.'", "next": "why_me"},
   {"label": "Ask the white wolf — the quiet one — what the others are thinking.", "next": "quiet_one"}
  ]
 },
 "stand": {
  "chapter": "Chapter 2: The Ember Does Not Flicker",
  "narrator": "You plant your feet, square your shoulders, and speak to the dark like it owes you rent.",
  "text": "'I don't talk to voices in the woods,' you call into the clearing, and your voice does not shake, which surprises you as much as it surprises the wolves. 'Whoever you are — show yourself, or state your business, because my bedtime was three minutes ago.' The clearing erupts: the storm-grey wolf throws his head back and LAUGHS, a sound like a rockslide with feelings. 'EMBER,' he announces to his pack. 'The ember talks back.' The five of them step into the moonlight — the largest of the five, KAEV, the storm-grey one, alpha of the Shadowpaw Pack. 'Business,' he says. 'The moon chose you. We object to the moon's choices rarely, but this one we salute. Come home, little ember. Come be bonded.'",
  "choices": [
   {"label": "'Home. You say home like I have one. ...Convince me.'", "next": "bond_offer"},
   {"label": "'What do I get out of this? I'm asking for a contract.'", "next": "why_me"},
   {"label": "Study the wolves — especially the quiet white one hanging back.", "next": "quiet_one"}
  ]
 },
 "kneel": {
  "chapter": "Chapter 2: The Old Stories Were Real",
  "narrator": "You kneel in the leaves and bare your neck to five strangers, which is either the bravest or the most foolish thing you have ever done.",
  "text": "The moment your brow touches the dirt, the bond SNAPS into place — not painful, but enormous, like diving into a lake you didn't know was there. Suddenly you are not alone in your own head. Five presences surround you: KAEV, storm-grey, ancient and warm as a hearth; RAVNA, rust-furred, sharp as a whetted knife and twice as honest; BRON, black-furred, the joker; SELLA, white as snow, who has not spoken yet; and the fifth, quietest, the smallest — PIP, the pup, who is already pressed against your side, humming something that feels like a name you half-remember. KAEV's voice, astonished: 'The bond took you in four seconds. It usually takes a year of courtship. Little ember — do you understand what this means?' 'It means,' says RAVNA dryly, 'he is ours now. Welcome to the Shadowpaw Pack.'",
  "choices": [
   {"label": "'Then teach me everything. Start with why the moon chose me.'", "next": "bond_offer"},
   {"label": "'Wait — PIP hummed my name. How does he know my name?'", "next": "pip_secret"},
   {"label": "Ask KAEV, alpha to alpha: 'What do I owe the pack?'", "next": "why_me"}
  ]
 },
 "why_me": {
  "chapter": "Chapter 3: The Ember Prophecy",
  "narrator": "The truth, it turns out, is older than any pack and simpler than any prophecy.",
  "text": "KAEV settles in the leaves like a storm deciding to rest. 'Once a generation,' he rumbles, 'the moon lights a human — not a wolf, never a wolf — and that human burns so brightly the bond can find them from three valleys away. We called it the Ember. The Silverfangs rejected you because they were afraid of what they could not control. We are not afraid.' RAVNA rolls her eyes so hard you feel it in your teeth. 'Half the pack was afraid,' she admits. 'Bron was excited. Bron is always excited.' 'I am the emotional support,' BRON agrees proudly. 'And the white one,' he adds, glancing at SELLA, 'has been arguing with the moon about you for three nights. She lost. The moon always wins. The moon, it turns out, has taste.'",
  "choices": [
   {"label": "Accept the bond. Fully. Now.", "next": "bond_accept"},
   {"label": "'Why is SELLA fighting the moon over me?'", "next": "sella_secret"},
   {"label": "'I need a day to think. Treat me to stew and let me earn it.'", "next": "stew"}
  ]
 },
 "quiet_one": {
  "chapter": "Chapter 3: The White Wolf Who Watches",
  "narrator": "Of the five, the white one — SELLA — has said nothing. But she is the one whose eyes keep finding yours.",
  "text": "While the others bicker — BRON teaching PIP to fetch a stick the size of a toddler, RAVNA pretending not to watch you — you focus on SELLA. Her voice arrives in your mind like snowfall: quiet, precise, older than she looks. 'They hear the moon's choice,' she says. 'I hear yours. Your bond-fire is not the bright one the prophecy promises. It is the steady one. The one that does not go out.' A pause. 'The moon chose you because the dark is long this century, little ember. And steady fires are the ones that save packs.' BRON butts in loudly: 'SHELLA IS BEING DEEP AGAIN. IT IS MY TURN TO BE DEEP. OK: I am deep about you.'",
  "choices": [
   {"label": "Trust SELLA. Ask her what the pack is really afraid of.", "next": "sella_secret"},
   {"label": "'Deep, Bron? Say more. Please. This is the funniest thing that's happened all year.'", "next": "stew"},
   {"label": "Open your mind fully to all five at once. See what a pack bond really feels like.", "next": "bond_accept"}
  ]
 },
 "pip_secret": {
  "chapter": "Chapter 3: The Pup Who Knew",
  "narrator": "PIP the pup has your name in his hum. Pups do not know names. Pups do not know anything. This is, objectively, a problem — and also the most wonderful thing that has ever happened to you.",
  "text": "KAEV's ears flatten. RAVNA goes very still. Even BRON stops being deep. SELLA, finally, speaks: 'He does not know how he knows. The young of our pack sometimes hear the ember before the ember hears them. It is not prophecy. It is... recognition.' 'Recognition of WHAT?' you ask. PIP presses closer, and his hum resolves into words you somehow understand: 'You waited for us. Every night for a year, at the gate you were rejected from. You left food for the orphans of the pack. You never told anyone.' The clearing is silent. KAEV bows his great storm-grey head — an alpha, bowing, to a human. 'That,' he says softly, 'is why the moon chose you. Not fire. Recognition. You remembered us when the pack forgot you.'",
  "choices": [
   {"label": "'Then let me come home. Properly. As a bonded member.'", "next": "bond_accept"},
   {"label": "'I left food for orphans. That's all. Don't make it into a legend.'", "next": "stew"},
   {"label": "Ask PIP, gently: 'What else do you remember that I've forgotten?'", "next": "pip_memory"}
  ]
 },
 "sella_secret": {
  "chapter": "Chapter 3: SELLA's Argument with the Moon",
  "narrator": "The white wolf has been fighting the moon on your behalf for three nights. Nobody has told you why. That is about to change.",
  "text": "SELLA's voice is quieter than the others, like she is used to rooms not expecting her to speak. 'I argued with the moon because prophecies are written in flames,' she says, 'and flames do not consider who burns. The scroll named the ember a weapon against the Hollow Winter. Weapons burn out, little ember. I told the moon: choose the one who will not burn out. Choose the steady one.' 'And the moon agreed?' 'The moon,' says SELLA, 'laughed. And said: she does not know she is steady yet. That is why she must be bonded — so she never has to be steady alone.' BRON, loudly: 'THIS IS WHY I DO NOT DO MOONS. MOONS DO THINGS.'",
  "choices": [
   {"label": "'Then bond me. Not as a weapon. As yours. All five of yours.'", "next": "bond_accept"},
   {"label": "'What is the Hollow Winter? Start talking, SELLA.'", "next": "hollow"},
   {"label": "Joke: 'So I'm the pack's space heater. Great. Finally, utility.'", "next": "stew"}
  ]
 },
 "pip_memory": {
  "chapter": "Chapter 4: The Memory in the Hum",
  "narrator": "PIP's hum opens a door in your memory you didn't know was locked — and what walks out of it changes everything.",
  "text": "The pup nuzzles your palm, and suddenly you REMEMBER: the year at the rejected gate was not the first time you met these wolves. Three winters ago, during the worst blizzard of your life, a storm-grey wolf with an old scar across his muzzle carried you two miles out of a whiteout on his back. You never saw his face. You woke in a warming-hut with a blanket and a half-eaten fish cake and a note in paw-print charcoal: 'EAT. THE MOUNTAIN IS LONG. — K.' He was KAEV. He has been carrying you, in his own way, ever since. KAEV's voice, embarrassed for the first time in four seconds of known history: 'That was one fish cake. One.' RAVNA: 'He told us it was one fish cake. He told us for three years.' BRON: 'I WOULD HAVE CARRIED YOU IN A BLIZZARD FOR THE FISH CAKE.'",
  "choices": [
   {"label": "'KAEV. Look at me. Thank you. Then: bond me, alpha.'", "next": "bond_accept"},
   {"label": "'Three years of fish-cake propaganda? I need stew. And details.'", "next": "stew"}
  ]
 },
 "hollow": {
  "chapter": "Chapter 4: The Hollow Winter",
  "narrator": "Every pack has a monster in its closet. The Shadowpaw Pack's closet is the sky.",
  "text": "RAVNA answers, because RAVNA answers everything: 'The Hollow Winter is not a season. It is a hunger — an old thing that wakes when wolf-magic sleeps. It took our eastern cousins twelve years ago. It takes a generation every time, and it always takes the same way: it finds the loneliest fire and blows it out.' She glances at you. 'It has not found you yet. That is what SELLA fought the moon about — not whether you would be chosen, but whether you would be chosen ALONE.' KAEV's voice comes down like a hand on your shoulder: 'You will not be alone, ember. That was always the plan. The moon is sentimental. It will deny it.'",
  "choices": [
   {"label": "'Then let's not wait for the winter. Bond me now, and we hunt it.'", "next": "bond_accept"},
   {"label": "'What do I even DO against a hunger? I'm one human with a dull knife.'", "next": "stew"}
  ]
 },
 "stew": {
  "chapter": "Chapter 4: The Stew Council",
  "narrator": "You are not bonded yet. But you are being fed, which in wolf language is a courtship, a negotiation, and a threat, all at once.",
  "text": "The Shadowpaw den smells of pine smoke and rabbit stew and, confusingly, cinnamon — BRON's secret ingredient, which he defends with the intensity of a scholar and the hygiene of a raccoon. Five wolves argue around you about you: RAVNA wants tests, BRON wants a nap, PIP has fallen asleep against your boot, SELLA says nothing and watches the door, and KAEV lets them all argue while quietly steering every topic back to your comfort. When at last it is just the alpha and you over the fire, KAEV says: 'The pack does not rush the bonded, little ember. But I will tell you what the stew knows: every wolf who ever sat this close to a fire eventually warms. That is not magic. That is simply what fires do.'",
  "choices": [
   {"label": "'Then I'm tired of being cold. Bond me, KAEV.'", "next": "bond_accept"},
   {"label": "'Tell me about the Hollow Winter first. All of it. Then decide.'", "next": "hollow"},
   {"label": "Feed PIP a piece of the cinnamon bread and watch his tail go fusion-mode.", "next": "pip_secret"}
  ]
 },
 "bond_offer": {
  "chapter": "Chapter 3: The Offer",
  "narrator": "Five wolves. One offer. No small print, which should worry you more than it does.",
  "text": "KAEV lies down in the moonlight and gestures, with his whole enormous body, at everything: the den, the fire, the pack that is not his by blood but by choice — BRON mid-juggle with a pinecone, RAVNA pretending she isn't listening, SELLA watching the treeline, PIP asleep on your pack like it owes him money. 'This is the Shadowpaw Pack,' KAEV says. 'We reject nothing. We bond everything. The bond is not a collar, little ember — it is a hearth. You may leave it at any time. That is the part the Silverfangs could never understand: a pack that can be left is a pack worth staying in.' The silence after that is the longest and warmest of your life so far.",
  "choices": [
   {"label": "'I'm staying. Bond me — all five of you. Hearth or nothing.'", "next": "bond_accept"},
   {"label": "'What happens to the Silverfangs when I'm bonded to five alphas-worth of family?'", "next": "silverfang_payback"},
   {"label": "'Say the old words. The binding words. I want it done right.'", "next": "old_words"}
  ]
 },
 "old_words": {
  "chapter": "Chapter 4: The Old Words",
  "narrator": "There are words older than any pack. KAEV knows them. So, disturbingly, do you.",
  "text": "KAEV begins the binding words in the wolf-tongue — low, rhythmic, older than language. And you hear them. Not with your ears. You hear them the way you hear your own thoughts: you KNOW the words. RAVNA stops mid-gnaw. BRON drops the pinecone. SELLA, for the first time in living memory, speaks two sentences at once: 'He knows the words. The ember knows the words.' PIP wakes fully and howls — not a howl of alarm but of recognition, a howl that says: THERE YOU ARE. THERE YOU ARE. KAEV's voice shakes, which you never thought you'd hear an alpha's voice do: 'Little ember. The moon did not choose you. The moon REMEMBERED you. You were one of us, three winters ago, before the rejection took your memory. The bond is not new. The bond is coming HOME.'",
  "choices": [
   {"label": "Speak the old words back. Complete the bond. Go home.", "next": "bond_accept"},
   {"label": "'Three winters ago... what did I lose? Tell me everything, KAEV.'", "next": "pip_memory"}
  ]
 },
 "silverfang_payback": {
  "chapter": "Chapter 4: The Silverfang Question",
  "narrator": "You ask about revenge. The pack looks at each other. Then the pack looks at you. Then BRON says something that will be quoted in this pack for a hundred years.",
  "text": "'Revenge?' RAVNA repeats, delighted. 'The ember asks for revenge. KAEV, the ember asks for REVENGE.' 'We do not hunt what does not hunt us,' KAEV rumbles. 'But we do not forget what rejected us.' SELLA speaks, quiet as ever: 'There is another way. When the bonded walk into the Silverfang valley, the pack will feel the bond through the earth. Every wolf there will know what they rejected: not a wolfless human. The ember. The one the moon remembers.' BRON, quietly, for once not deep or loud: 'And when they see you are not burned out... some of them will be sorry. Some of them will be ashamed. And shame, in wolves, is the beginning of respect.' You didn't ask for this. You realize, slowly, that you never wanted it. You wanted a gate to open.",
  "choices": [
   {"label": "'Then let's go home first. The valley can wait. Bond me.'", "next": "bond_accept"},
   {"label": "'No. Bond me — and then we walk into the Silverfang valley. Together.'", "next": "bond_accept"}
  ]
 },
 "bond_accept": {
  "chapter": "Chapter 5: The Bonding",
  "narrator": "Five presences. One heartbeat. The moment the ember stops being alone in its own head forever.",
  "text": "They circle you — KAEV at your front, RAVNA at your left, BRON at your right, SELLA at your back, PIP curled at your feet like a living weight — and KAEV speaks the last of the old words, and the bond comes down like snowfall into a still lake: five hearts opening into yours at once, and yours opening into five times as many. You feel KAEV's century of careful patience. RAVNA's loyalty so sharp it rings. BRON's joy, unashamed. SELLA's watchfulness, and beneath it, finally, something like peace. PIP's hum, which is your name, which is now also theirs. And underneath all five, one thought, rolling through you like a warm tide, in five voices at once: HOME. HOME. HOME. Somewhere far away, a gate you were once rejected from creaks in the wind — and for the first time in your life, the word 'alone' has no referent.",
  "choices": [
   {"label": "Step into the den. Meet the family. Begin.", "next": "golden"},
   {"label": "First: walk to the Silverfang valley. Let them see what they rejected.", "next": "payback"}
  ]
 },
 "payback": {
  "ending": "THE EMBER'S COMEBACK ENDING",
  "chapter": "★ THE EMBER'S COMEBACK ★",
  "narrator": "You did not burn the Silverfangs. You did something worse: you made them sorry.",
  "text": "You walk into the Silverfang valley at moonrise with five bonded wolves at your back, and the whole pack feels the bond through the earth before they see it. The old alpha — the one who rejected you — comes to the gate alone, which is the bravest thing he has ever done, and the smallest. 'We were afraid,' he says. 'Of course you were,' you tell him, and your voice does not shake, because embers do not shake, and you are, you realize now, what the moon always meant: not a weapon. A hearth. 'Your pack is welcome at our fire,' you say, 'the night you learn to knock.' The Silverfangs do not join you that night. But three winters later — when the Hollow Winter comes, and finds only steady fires it cannot blow out — it is the Silverfangs who knock. And it is PIP who answers the door, because PIP always answers the door. THE END.",
  "choices": [
   {"label": "Read Again — from the beginning", "next": "start"}
  ]
 },
 "golden": {
  "ending": "THE GOLDEN ENDING: The Ember Comes Home",
  "chapter": "★ THE GOLDEN ENDING ★",
  "narrator": "One human. Five wolves. One bond that the moon itself wrote, and the ember finished.",
  "text": "The den is warm, the stew is cinnamon-quiet, and for the first time in your life the fire you carry is one five others are feeding. KAEV teaches you the old words properly. RAVNA teaches you to sharpen your knife — finally. BRON teaches you nothing and is an excellent emotional support. SELLA teaches you the watchman's silence, and in exchange you teach her to nap. PIP teaches you that hums are how packs say 'I am here.' And when the Hollow Winter finally wakes, decades from now, it will find a pack that is not one fire but six, braided into a bond the dark cannot divide — because the loneliest thing in the world is a wolf without a pack, and the second loneliest is an ember that thinks it burns alone. Neither of you will ever be that again. THE END — or: once more unto the stew. Your call, ember.",
  "choices": [
   {"label": "Read Again — from the beginning", "next": "start"}
  ]
 }
}

ww_badges = """      <span class="badge">Pack bond</span>
      <span class="badge">Found family</span>
      <span class="badge">Moon-chosen ember</span>
      <span class="badge gold" id="endings-badge">0 / 2 endings</span>"""

if __name__ == "__main__":
    build_file(
        "the_pack_bond.html",
        "The Pack Bond",
        "An interactive wolf-tale — one human, five wolves, and a bond the moon wrote before you were born",
        ww_badges,
        ww_css_bg, ww_header, ww_main, "",
        "packbond_endings",
        ww_story,
        "Two endings, one hidden valley. An original interactive wolf-tale — no wolves were harmed; several were fed cinnamon bread.",
    )

