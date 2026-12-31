# build_spicy.py — steamy editions (R-tier: tension + fade-to-black, no explicit scenes)
from build_stories import build_file

# ---------- shared "steam" CSS builder ----------
def steam_css(c):
    header = f"""  header {{ background: linear-gradient(150deg, {c['h1']}, {c['h2']}); color: {c['ink']}; text-align: center; padding: 40px 24px 30px; border-bottom: 4px solid {c['accent']}; }}
  header h1 {{ font-size: 2rem; font-weight: 700; letter-spacing: .5px; line-height: 1.2; }}
  header .subtitle {{ margin-top: 10px; font-size: .95rem; opacity: .85; font-style: italic; }}
  .badges {{ margin-top: 16px; display: flex; gap: 8px; justify-content: center; flex-wrap: wrap; }}
  .badge {{ font-size: .78rem; padding: 4px 12px; border-radius: 20px; background: rgba(255,255,255,.08); border: 1px solid {c['accent']}66; }}
  .badge.gold {{ background: {c['accent']}; color: {c['goldink']}; border-color: {c['accent']}; font-weight: bold; }}"""
    main = f"""  .main {{ padding: 28px 30px 20px; }}
  .chapter-tag {{ display: inline-block; font-weight: bold; letter-spacing: 1px; text-transform: uppercase; font-size: .82rem; color: {c['tag']}; border-bottom: 2px solid {c['accent']}; padding-bottom: 4px; margin-bottom: 18px; }}
  .chapter-tag.ending {{ color: {c['gold']}; border-color: {c['gold']}; }}
  .narrator {{ font-style: italic; font-size: 1.08rem; color: {c['narr']}; line-height: 1.65; margin-bottom: 16px; border-left: 3px solid {c['accent']}; padding-left: 14px; }}
  .story-text {{ font-size: 1.05rem; line-height: 1.8; margin-bottom: 26px; }}
  .choices {{ display: flex; flex-direction: column; gap: 12px; margin-bottom: 24px; }}
  .choice-btn {{
    font-family: inherit; font-size: .98rem; text-align: left;
    padding: 14px 18px; background: {c['btnbg']}; border: 1px solid {c['border']}; border-left: 4px solid {c['accent']};
    border-radius: 8px; cursor: pointer; color: {c['ink']}; transition: all .18s ease;
  }}
  .choice-btn:hover {{ background: {c['accent']}; color: {c['hoverink']}; transform: translateX(6px); }}
  .controls {{ display: flex; gap: 10px; align-items: center; flex-wrap: wrap; border-top: 1px solid {c['border']}; padding-top: 16px; }}
  .ctrl-btn {{
    font-family: inherit; font-size: .88rem; padding: 7px 14px; background: {c['btnbg']};
    border: 1px solid {c['border']}; border-radius: 20px; cursor: pointer; color: {c['narr']}; transition: background .15s;
  }}
  .ctrl-btn:hover {{ background: {c['hoverbtn']}; }}
  .ctrl-btn:disabled {{ opacity: .45; cursor: default; }}
  .path-count {{ font-size: .85rem; color: {c['muted']}; font-style: italic; }}
  .endings-drawer {{ display: none; margin-top: 16px; padding: 14px; background: {c['h2']}; border: 1px dashed {c['border']}; border-radius: 10px; font-size: .88rem; line-height: 2.1; }}
  .endings-drawer.open {{ display: block; }}
  .ending-chip {{ display: inline-block; padding: 3px 10px; border-radius: 14px; margin: 2px 4px 2px 0; font-size: .8rem; }}
  .ending-chip.found {{ background: {c['accent']}; color: {c['goldink']}; }}
  .ending-chip.unfound {{ background: {c['btnbg']}; color: {c['muted']}; }}
  .footer-note {{ text-align: center; font-size: .8rem; font-style: italic; color: {c['muted']}; padding: 0 16px 22px; }}"""
    return header, main


def build_steamy(fname, title, subtitle, badges, palette, css_bg_over, storage_key, story, footer):
    header, main = steam_css(palette)
    css_bg = {
        'font': "'Segoe UI', Georgia, serif",
        'body_bg': f"linear-gradient(165deg, {palette['body1']} 0%, {palette['body2']} 60%, {palette['body3']} 100%)",
        'color': palette['ink'],
        'book_bg': palette['book'], 'radius': "16px", 'text': palette['ink'],
        'shadow': "0 20px 60px rgba(0,0,0,.65)", 'border': palette['border'],
        'accent2': palette['accent'],
    }
    build_file(fname, title, subtitle, badges, css_bg, header, main, "", storage_key, story, footer)


# ============================================================
# 1) THE PACK BOND — STEAMY EDITION (fated mates, why-choose)
# ============================================================
PB_PAL = {
    'h1': '#1a0f1e', 'h2': '#3d1230', 'accent': '#e05a6c', 'ink': '#f4e6ec',
    'goldink': '#3d0a14', 'gold': '#f0b45e', 'tag': '#f09aab', 'narr': '#d9a8b8',
    'btnbg': '#2a1424', 'border': '#5c2742', 'hoverink': '#fff', 'hoverbtn': '#3d1c31',
    'muted': '#9c7186', 'body1': '#120a14', 'body2': '#241026', 'body3': '#38122c',
    'book': '#1c0f18',
}

PB_STORY = {
 "start": {
  "chapter": "Chapter 1: The Mate-Night",
  "narrator": "You are CAL VEYRA, twenty-three, rejected by the Silverfang Pack for having no wolf-blood. Tonight the moon rises — and five ancient wolves find you in the treeline, and one of them stops breathing.",
  "text": "The clearing smells of pine and rain and something older. Five wolves surround you: storm-grey, black, rust, white, and a pup. But it is the storm-grey alpha — KAEV — who goes rigid, whose pupils blow wide in the moonlight, whose voice enters your skull like a hand closing gently around yours: 'Oh. OH. The ember is MINE. The moon knew. The moon always knew.' The bond SNAPS into place before you can run — not a proposal this time. A recognition. Five hearts beat suddenly in time with yours, and under all of them, one voice, rough with a century of loneliness: 'Run if you must, little ember. It only makes the catching sweeter.'",
  "choices": [
   {"label": "Run. (He said it makes the catching sweeter. Run anyway.)", "next": "run"},
   {"label": "Stand your ground: 'Neither of us said yes yet, alpha.'", "next": "stand"},
   {"label": "Let the bond take you. Close your eyes. Fall backward into the leaves.", "next": "fall"}
  ]
 },
 "run": {
  "chapter": "Chapter 2: You Cannot Outrun a Mate-Bond",
  "narrator": "You run. The forest blurs. And yet — with every step, the bond PULLS, gold-hot at your sternum, like a hook in air. After a mile, you collide with a wall of storm-grey fur.",
  "text": "KAEV. Of course it is KAEV. He did not chase. He simply... was where the forest ended, breathing hard, eyes glowing like banked fire, and when the bond lashed around you both he made a sound you will never forget — a growl that folds into a shudder, a predator's snarl going liquid with relief. 'You ran four miles,' he says in your mind, his muzzle brushing the pulse of your throat — not biting. Asking. 'Do you know what that felt like? Every step away, ringing here like a bell? Come back to the den with me, ember, and I will spend the rest of my lives making it up to you.' Behind him, in the treeline, you hear four wolves settle in — a circle, an audience, a family waiting to see what you do with their alpha's whole heart.",
  "choices": [
   {"label": "'Tell me what I'm agreeing to. All of it. Then we go back.'", "next": "terms"},
   {"label": "Step closer. Press your forehead to his muzzle. 'I'm not going anywhere.'", "next": "first_night"},
   {"label": "'Why me? Five of you — and the moon picked ME?'", "next": "why_me"}
  ]
 },
 "stand": {
  "chapter": "Chapter 2: The Ember Sets Its Own Terms",
  "narrator": "You plant your feet. Five alphas-worth of wolf stares you down. One of them, the storm-grey one, is visibly fighting himself not to crowd you.",
  "text": "'Neither of us said yes yet,' you repeat, and the clearing goes very quiet, and then KAEV — ancient, terrible, six hundred pounds of apex predator — sits down in the leaves like a scolded dog. 'Correct,' he rumbles, and his voice shakes. 'The bond is real. The claiming is not yet. A mate-bond forced is no bond at all, and the Shadowpaw Pack has waited three generations for an ember — we will not ruin one with impatience.' The rust-furred she-wolf huffs a laugh. 'HE IS THE MOST DANGEROUS WOLF IN FOUR VALLEYS,' she announces to the others, 'AND HE IS SITTING ON A ROCK LIKE A LIBRARY BOOK.' 'SHE IS RIGHT,' KAEV agrees, without a hint of shame, eyes never leaving yours. 'I am whatever keeps you listening, ember. What are your terms?'",
  "choices": [
   {"label": "'My terms: no claiming without a yes. Court me first. properly.'", "next": "terms"},
   {"label": "'Terms? For a bond the moon already signed? ...Sit closer, alpha.'", "next": "first_night"},
   {"label": "Ask the quiet white wolf — SELLA — why the moon chose you.", "next": "why_me"}
  ]
 },
 "fall": {
  "chapter": "Chapter 2: Down Into the Leaves",
  "narrator": "You close your eyes and fall backward, and the forest catches you — roots and needles and, finally, arms like a landslide: KAEV, cradling you, heart thundering in his chest like a drum circle.",
  "text": "The bond settles around you like a warm tide, and through it you feel them all — not just KAEV. RAVNA's astonishment. BRON's delighted howl. SELLA's quiet 'there you are.' Even PIP, the pup, pressed against your calf, humming your name like a lullaby he was always going to sing. And KAEV, above you, voice wrecked: 'Three generations, ember. Three generations of wolves waiting for the moon to light someone, and when it finally did, I was the one standing closest.' His thumb — impossibly gentle for a hand that could crush stone — traces your jaw. 'Last chance to run,' he whispers. 'I won't ask twice. But I will wait forever.'",
  "choices": [
   {"label": "Pull him down into the kiss. The bond flares gold.", "next": "first_night"},
   {"label": "'Wait. Talk to me first. Who am I to all of you?'", "next": "why_me"},
   {"label": "'Forever is a big word. Tell me what forever looks like.'", "next": "terms"}
  ]
 },
 "why_me": {
  "chapter": "Chapter 3: Three Generations of Waiting",
  "narrator": "The story, it turns out, is older than the rejection, older than the pack, older than you — and it ends, as these things do, with a name spoken like a prayer.",
  "text": "SELLA speaks, and her voice is snow falling on a grave: 'The first ember was our mother. She was human, and she burned so steady the whole pack was warmed by it, and when she died the moon promised: another would come. Three generations of wolves have loved the idea of an ember. Only KAEV loved the possibility of one as a PERSON.' KAEV's voice comes next, low: 'Because you are the one who left food at the rejected gate. Every night for a year. For orphans who threw stones at you.' The bond pulses — and suddenly you feel it from the inside: his century of loneliness, his fear that the promise was a lie, and now, now you, standing in the leaves smelling of rain and kindness. 'So yes,' he says. 'The moon chose you. But choosing you — that is mine to do, every day, for as long as you let me.'",
  "choices": [
   {"label": "'Then let me choose you back. Start with dinner. End with... whatever this is.'", "next": "first_night"},
   {"label": "'All of you waited. What about RAVNA? BRON? SELLA? What do THEY want?'", "next": "pack_wants"},
   {"label": "'I was rejected for having no wolf-blood. And the moon sent five wolves. Make sense of it.'", "next": "terms"}
  ]
 },
 "terms": {
  "chapter": "Chapter 3: The Courtship Contract",
  "narrator": "You write the terms of your own heart, and the most dangerous alpha in four valleys signs them with a paw print and a promise.",
  "text": "The terms, as it turns out, matter to him more than they should. 'No claiming without a spoken yes,' you say, and KAEV nods slowly. 'Agreed.' 'No pack politics using me against the Silverfangs.' 'Agreed — though the valley will regret your name eventually, and I will not stop it.' 'Court me. In the open. In front of all five of you, so I know what I'm walking into.' He laughs — a rockslide with feelings — and the sound goes through the bond and settles in your chest like sunlight. 'Ember,' he says, 'you have no idea what you are asking for. The courtship of the Shadowpaw Pack is a war five wolves are waging over one human's heart. You will not survive it un-loved.' BRON, loudly, from the treeline: 'I BEAT YOU TO IT WITH CINNAMON BREAD, BY THE WAY. I LET HIM THINK HE WON.' RAVNA: 'NO ONE LETS YOU THINK ANYTHING, BRON.'",
  "choices": [
   {"label": "'Good. I want to be loved badly and loudly. Take me home, alpha.'", "next": "first_night"},
   {"label": "'Five of you. Explain the pack's side of this — all of it, tonight.'", "next": "pack_wants"},
   {"label": "Kiss him before he can add one more clause.", "next": "first_night"}
  ]
 },
 "pack_wants": {
  "chapter": "Chapter 3: What the Pack Wants",
  "narrator": "One by one, in the firelight, five wolves tell you what it means to be bonded to an ember. None of them lie. That is the terrifying part.",
  "text": "RAVNA goes first, blunt as a whetted knife: 'I want a pack that stops pretending it is fine. The ember sees through us. It is uncomfortable. I am going to be bonded anyway.' BRON: 'JOY. LOUD JOY. SOMEONE TO LAUGH AT MY DEEP THINGS.' SELLA is last, and her voice is so quiet you feel it in your teeth: 'I want to stop watching the treeline. For the first time in my life, I want to look at the fire instead of the dark.' And KAEV — KAEV says nothing at all. He simply takes your hand, presses it to the scar on his muzzle where the first ember's memory lives, and the bond shows you: a century of waiting, and one sentence, repeated like a heartbeat: please. please. please let it be you. The fire pops. Nobody breathes.",
  "choices": [
   {"label": "'Then let me be yours. All of you. Start tonight.'", "next": "first_night"},
   {"label": "'KAEV. Look at me. ...Say it properly. The old words.'", "next": "old_words"},
   {"label": "Tear up. 'This is too much, too fast. Give me the den, the fire — and time.'", "next": "slow_burn"}
  ]
 },
 "old_words": {
  "chapter": "Chapter 4: The Old Words",
  "narrator": "There are words older than any pack. You know them. You have always known them. KAEV knows too — and his hands are shaking.",
  "text": "He begins them low, in the wolf-tongue, and you answer — and the words arrive in your mind like memories of things that haven't happened yet, which is exactly what a mate-bond is. The bond IRIZES: gold at the edges, ember-bright at the center, five hearts becoming one hearth. KAEV's forehead rests against yours, and for the first time the alpha of the Shadowpaw Pack sounds like what he is — a wolf who waited his whole life. 'Ember,' he says, and the word is a name now, YOUR name, in the oldest tongue. 'Claim me or don't. But say it while I can still hear my own thoughts.' The pup howls — a howl of recognition, of homecoming. Somewhere in the dark, the Silverfang valley's border-bells begin, very softly, to ring. The moon, which has been listening all along, considers you.",
  "choices": [
   {"label": "'I claim you. Heart, hearth, and hubris, KAEV of the Shadowpaw.'", "next": "fade_night"},
   {"label": "'Claim ME first, alpha. Show me what a mate-bond feels like from the inside.'", "next": "first_night"},
   {"label": "'Not tonight. Tonight: the den, the fire, and five wolves who learn to share a blanket.'", "next": "slow_burn"}
  ]
 },
 "first_night": {
  "chapter": "Chapter 4: The Den, the Fire, the Five of You",
  "narrator": "The den is warm. The fire is low. The bond hums between you like a struck bell that never stops ringing — and KAEV asks, one more time, because he always asks.",
  "text": "'Last chance,' he murmurs, his breath warm against your mouth, his great hand cupping your face like something fragile and furnace-hot all at once. 'Say the word, ember, and I will spend every life I have making sure you never doubt why I'm holding you like this.' The bond shows you the answer before you speak: not just his want — his TERROR of it, his century of waiting folded into one trembling wolf asking permission. RAVNA has already banked the fire higher. BRON has produced cinnamon bread, because of course he has. SELLA posts herself at the den's mouth — not a guard tonight. A hostess. PIP falls asleep against your knee, mid-hum. You look at five wolves holding their breath.",
  "choices": [
   {"label": "'Not tonight. But every night after, if you'll keep asking like this.'", "next": "slow_burn"},
   {"label": "Kiss him. Let the bond do the talking. (Fade — the fire burns low.)", "next": "fade_night"},
   {"label": "'All five of you waited three generations. Nobody is being left out of this hearth.'", "next": "pack_claim"}
  ]
 },
 "slow_burn": {
  "chapter": "Chapter 5: The Slow Burn",
  "narrator": "You choose the long way — and the Shadowpaw Pack, it turns out, has never had to wait for anything in its life. Except this.",
  "text": "The courtship, it turns out, is a war five wolves are waging over one human's heart, and you win every battle without firing a shot. KAEV carries you over every stream, including the decorative ones. RAVNA spars with you at dawn and loses on purpose, then makes you prove it by sparring again. BRON's deep-thought speeches now end with you asleep on his broad, unbothered shoulder. SELLA begins, astonishingly, to nap in the sun. And PIP — PIP simply follows you everywhere, humming, a tiny furry reminder that you are, permanently, someone's home. Six months in, on the night the northern lights come down like a pack settling, KAEV finds you on the ridge. 'Ember,' he says, 'I have waited three lifetimes. I am patient. But the moon is showing me something, and it says: soon.'",
  "choices": [
   {"label": "'Soon, then. Take me to the den, alpha. Finish what the moon started.'", "next": "fade_night"},
   {"label": "'The Silverfang bells are ringing. Something is coming. Face it with me first.'", "next": "silverfang"},
   {"label": "'Say it in the old words. On the ridge. Under the lights. Now.'", "next": "old_words"}
  ]
 },
 "silverfang": {
  "chapter": "Chapter 5: The Silverfang Bells",
  "narrator": "The rejected pack at the border — bells ringing at moonrise, which is either an invasion or an apology. With wolves, it is usually both.",
  "text": "The Silverfang alpha walks to the border alone, hat in hands — the same alpha who rejected you at the gate, and who now cannot meet your eyes. 'The Hollow Winter is coming early,' he says. 'Our seers are dying. Our pups are born cold. And your border-bells...' He glances at KAEV, at the five of you standing together, bond-flushed and ember-bright. '...rang for three nights straight. They say an ember can burn back the dark. They say a whole pack bonded to one ember can.' KAEV steps between you and the border, low growl, protective as bedrock. But you step around him — because you remember the gate, and the stones, and the year of food you left for orphans who never knew. 'I'm not their weapon,' you tell the Silverfang alpha. 'But I'm not their stone either. Tell your seers: bring pups to the border. The ember will decide — and the ember does not forget, but it does not stay bitter either.'",
  "choices": [
   {"label": "Lead the ember-rite at the border. Burn back the dark. Together.", "next": "ember_rite"},
   {"label": "'Decide later. Tonight belongs to my pack. KAEV. Take me home.'", "next": "fade_night"},
   {"label": "Offer the Silverfangs a truce — on the condition they apologize to every orphan.", "next": "truce"}
  ]
 },
 "truce": {
  "ending": "THE TRUCE-MAKER ENDING",
  "chapter": "★ THE TRUCE-MAKER ★",
  "narrator": "You did not burn the Silverfangs. You did something the four valleys were not sure wolves were capable of: you forgave them out loud, and made them earn it.",
  "text": "The apology takes a season. The orphans get their food back — properly, publicly, with the Silverfang alpha on his knees in the mud saying each name himself. And when the Hollow Winter finally comes, it finds four valleys' worth of fires instead of one, and an ember at the center of a bond so wide and so strange and so stubbornly warm that the dark simply... does not stay. KAEV watches you from across the den fire that night, the way he has watched you for a year, and when you catch him he does not look away. 'You know,' he says, 'I ran the math of three lifetimes. In every single one, I fall for you in the treeline. In every single one, I am wrong about how much worse and better it gets.' He reaches across the fire. You take it. Outside, the snow falls upward like the dark has given up. THE END — or: the first warm night of four valleys. Your call, ember.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 },
 "ember_rite": {
  "ending": "THE EMBER-OF-FOUR-VALLEYS ENDING",
  "chapter": "★ THE EMBER OF FOUR VALLEYS ★",
  "narrator": "They called you a weapon. You proved you were something older: the fire that packs gather around when the dark gets teeth.",
  "text": "The rite takes seven nights. On the seventh, you stand at the border with KAEV's hand in yours and five wolves at your back and two hundred Silverfang pups wrapped in Shadowpaw furs at your feet, and you let the bond BURN — not at the Sky, but down, into the earth, into the cold places where the Hollow Winter sleeps. The dark does not scream. It simply thins, like fog off a river, like it was never as big as the seers said. When it is over, no one remembers being cold. The Silverfang alpha bows his head — all the way, the way alphas bow to hearths and to mothers. KAEV's voice, in your mind, wonder-struck: 'Three generations waited for an ember. You are the first one to make the dark apologize.' The bond settles around you all, warm and vast and finally, finally home. THE END.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 },
 "fade_night": {
  "ending": "THE GOLDEN ENDING: Claimed by the Moon",
  "chapter": "★ THE GOLDEN ENDING ★",
  "narrator": "One human. Five wolves. One bond the moon wrote three generations ago — and finally, finally, signed.",
  "text": "What happens in the den that night belongs to the fire, the pup's steady hum, and five hearts that have waited longer than most forests. The bond goes gold, then white, then a color that does not have a name in any tongue — and when morning comes through the den's mouth, KAEV's forehead is resting against yours, his great hand wrapped around yours like a vow, and the mark on your wrist — three silver rings, the pack's oldest sign — itches warmly, a brand that feels exactly like being believed. RAVNA pretends not to watch, and watches. BRON is already crying and pretending it is the cinnamon bread. SELLA naps in the sun, at last, at the den's mouth, guard-post abandoned. PIP howls — a small, fierce, triumphant howl that says what all five of them have been too old or too young to say: THERE YOU ARE. THERE YOU ARE. AND NOW YOU ARE OURS, AND WE ARE YOURS, AND THE MOON CAN WATCH. THE END — or: every morning after. Your call, ember.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 },
 "pack_claim": {
  "ending": "THE WHOLE-HEARTH ENDING",
  "chapter": "★ THE WHOLE-HEARTH ENDING ★",
  "narrator": "You asked the impossible question — not 'who claims me' but 'can a hearth hold five wolves and one ember.' The pack answers the only way it knows how.",
  "text": "The answer, it turns out, is that a hearth does not choose. A hearth gathers. That night the bond settles into something the old tongues do not have a word for — not one mate, but a woven fire: KAEV's hand in yours, RAVNA's shoulder against yours, BRON's improbable joy, SELLA's rare sun-warmth, PIP's hum at your knee — five flames around one ember, and the ember at the center, finally, finally not burning alone. The Silverfang bells ring again at the border, but no one answers them; the den is too warm, the bread too good, the night too new. KAEV kisses your knuckles, one by one, the way wolves seal a treaty. 'Ember,' he says, 'three generations waited for the moon to send one fire. It sent a whole hearth instead. The moon,' he adds, with his whole enormous body pressed gently against yours, 'has never once been wrong about what packs need.' THE END.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 }
}

PB_BADGES = """      <span class="badge">🌶️ Steamy edition</span>
      <span class="badge">Fated mates</span>
      <span class="badge">Why choose</span>
      <span class="badge gold" id="endings-badge">0 / 4 endings</span>"""


# ============================================================
# 2) THE BOOKSHOP — STEAMY EDITION (slow burn to ignition)
# ============================================================
BS_PAL = {
    'h1': '#2a0e14', 'h2': '#4a1622', 'accent': '#c9a227', 'ink': '#f5e9dd',
    'goldink': '#2a1c05', 'gold': '#e8c56a', 'tag': '#e0b08a', 'narr': '#d9b49a',
    'btnbg': '#33141d', 'border': '#6b3040', 'hoverink': '#fff', 'hoverbtn': '#47202c',
    'muted': '#a8836f', 'body1': '#1c0a0f', 'body2': '#31121a', 'body3': '#471b26',
    'book': '#241016',
}

BS_STORY = {
 "start": {
  "chapter": "Chapter 1: The Collision (Deluxe Edition)",
  "narrator": "You are ELIAS HAWTHORNE, famous recluse, eleven days from a deadline and four months from ever leaving your house again. She is MAREN ELLIS, and she is standing in a doorway in the rain, and the moment you step on her hand you both feel something arrhythmia-shaped.",
  "text": "The rain came down like the sky had something to prove. You ducked into the only doorway on Kestrel Street — ELLIS & CO. FINE BOOKS, hand-painted, EST. NOWHERE — and stepped on something small and furious and dripping. Her hand. Her eyes. A full four seconds of rain-silence while two people look at each other too closely for a doorway. 'Well,' she says at last, voice lower than the thunder, 'this is either a meet-cute or a mugging. Which are you, author?' Her cat ODYSSEUS, from a throne of first editions inside, yawns like a critic. You cannot feel your hands. You are a writer. Your hands are supposed to work. They have stopped working, apparently, over a BOOKSHOP.",
  "choices": [
   {"label": "Apologize properly — and mean it more than is polite.", "next": "apologize"},
   {"label": "Quote her own book back at her. Weaponized flirtation.", "next": "quote"},
   {"label": "Say the first word that comes out. (It is 'umbrella.' It is going to be a problem.)", "next": "umbrella"}
  ]
 },
 "apologize": {
  "chapter": "Chapter 2: A Sincere Apology, Near-Accidentally Charged",
  "narrator": "You apologize. You kneel to gather her books. Your hands brush. Neither of you pretends it was an accident, and the rain gets louder because someone has to.",
  "text": "'I'm sorry,' you say, and you mean it with your whole rearranged cardiovascular system, and you gather the books while she crouches beside you, and for one appallingly long moment your hands are stacked on the same wet hardcover and she is looking at you the way critics look at your book jacket — like she is deciding if the jacket is lying. 'You're Elias Hawthorne,' she says quietly. 'I have hated your books since I was nineteen.' Her thumb brushes your knuckle — just once, just to steady the book, which is a lie, and you both know it is a lie. 'Eleven days,' she adds, softer, 'until your publisher comes for the manuscript. I can hear the panic from here. It is very loud. Would you like to come inside and be quiet somewhere?'",
  "choices": [
   {"label": "Go inside. The tea will be too strong. The cat will judge you. Go anyway.", "next": "tea"},
   {"label": "'Your thumb just lied to me, Ellis. Was it a lie?'", "next": "thumb"},
   {"label": "Confess the whole truth: the blank page, the fear, the four months.", "next": "confess"}
  ]
 },
 "quote": {
  "chapter": "Chapter 2: Weaponized Literature, Continued",
  "narrator": "You recite the final line of her second novel from memory. She drops the book. This time you catch it. And her wrist.",
  "text": "'Some doors only open from the inside,' you say. The book hits the pavement. You catch it before it hits the pavement, and so does she — her wrist in your hand, her rain-warm palm against your pulse, and for one appallingly long second neither of you lets go. 'That's my book,' she says, from a very long way away, apparently. 'It's a good book.' 'It's MY book and you're a GHOST who does not leave his house and now he CATCHES WRISTS.' She does not pull her hand away. You notice. She notices you noticing. 'You've read all four,' she says. 'Not four,' you say. 'Four and a half. The fifth is in the margins of the library copy, and I have been arguing with you in it for six years.' Her eyes go wide. The rain, for once, has nothing to say.",
  "choices": [
   {"label": "Let go of her wrist. Slowly. 'Come argue with me properly. Inside.'", "next": "tea"},
   {"label": "Don't let go. 'Six years, Ellis. Say it back to me.'", "next": "thumb"},
   {"label": "Panic-flirt: 'This is what the deadline does to a man. He quotes love at strangers.'", "next": "confess"}
  ]
 },
 "umbrella": {
  "chapter": "Chapter 2: The Word Was 'Umbrella' (Expanded Cut)",
  "narrator": "The first word out of your mouth was 'umbrella.' The second word took four months to arrive. The intervening silence, however, is where the story actually lives.",
  "text": "'Umbrella,' you say. She blinks — and then she laughs, one sharp delighted bark, and the sound goes through you like a struck bell, and something in your chest reorganizes itself around it. 'That's it? I have knocked over a display of first editions and your entire vocabulary is one noun and a laugh I am going to think about at three in the morning?' She steps closer — closer than doorway distance, closer than stranger distance, close enough that you can smell bergamot and rain and the particular electricity of a person deciding whether you are trouble. 'Your hands,' she says, and her eyes drop to your ink-stained, shaking fingers. 'They haven't turned a page in months, have they?' She holds out the umbrella. It is suddenly very small for two people. It is suddenly very large for whatever happens next.",
  "choices": [
   {"label": "Step under the umbrella with her. Shoulder to shoulder. See what happens.", "next": "tea"},
   {"label": "'How did you know about my hands?' (The library copy. The margins. Six years.)", "next": "thumb"},
   {"label": "Tell her the truth, all at once, like a man with eleven days left.", "next": "confess"}
  ]
 },
 "thumb": {
  "chapter": "Chapter 3: Six Years in the Margins",
  "narrator": "The library copy. Your receipt in it like a fossil. Her annotations in three different pens across three different ages of her life. You have both been arguing in the margins for six years. Tonight, the argument becomes a conversation.",
  "text": "She fetches it like evidence in her own trial: the annotated copy, margins alive with your name misspelled, argued with, loved. 'Nineteen me wrote that you'd never write the honest one,' she says, reading over your shoulder, close enough that her breath registers. 'Twenty-two me bet her tuition on it.' A pause. Her shoulder against your arm, deliberate now. 'Twenty-six me was right, and I am still here, and I would like the record to show that I asked first.' Her finger rests on the line — chapter nine, the honest one, the one you never wrote. 'So write it,' she says, very quietly. 'Out loud. To me. I have waited six years to hear the author say the thing in the margin.' The shop is very quiet. Odyssey stops grooming himself, which is the cat equivalent of holding a breath.",
  "choices": [
   {"label": "Read chapter nine aloud. The honest one. All of it. To her.", "next": "read_aloud"},
   {"label": "Close the book. 'The margins were never the point. YOU were the point.' Then kiss her.", "next": "kiss"},
   {"label": "'Six years is a lot of waiting. Let me spend the next eleven making up for all of it.'", "next": "ignite"}
  ]
 },
 "confess": {
  "chapter": "Chapter 3: The Eleven Days, Confessed",
  "narrator": "You tell her everything: the blank page, the four months of ceiling, the fear that the well is dry. She listens the way people with good memories do — completely — and then she does the dangerous thing: she believes you.",
  "text": "The words come out in a rush, and when you are done the shop is very quiet except for the rain keeping its own appointment with the window, and Maren Ellis is looking at you like you just handed her the last page of her own book. 'So that's it,' she says softly. 'The famous Elias Hawthorne is a man who stopped.' 'Stopped,' you repeat. 'Yes.' She stands. She takes your hand — really takes it, fingers lacing, calloused from book-binding and warm — and leads you to the ladder, the kettle, the throne of first editions where Odyssey grants you an audience with his tail. 'Sit,' she says. 'Drink. And listen, because I only say this once and I have four novels of practice at saying it exactly wrong.' She sits across from you, too close. 'The authors I admire most write like someone they love is in the room. So: consider this an audition. And, Elias — consider me in the room.'",
  "choices": [
   {"label": "Stay. Write. All eleven days, at her counter, with her hand in yours when you can.", "next": "ignite"},
   {"label": "'An audition? Fine. But I want the part where I tell you what the room feels like.'", "next": "read_aloud"},
   {"label": "Cross the table. Close the distance the manuscript never could. Kiss her.", "next": "kiss"}
  ]
 },
 "tea": {
  "chapter": "Chapter 3: Bergamot and Thunder (Extended Cut)",
  "narrator": "The tea is too strong, the cat is too large, and the conversation is, against all professional advice, dangerously easy. By the second cup you have told her things you have never told an editor.",
  "text": "Her shop is smaller inside than it looks: walls of books, a ladder on a rail, a kettle that sings off-key. Odyssey conducts the whole operation from a throne of first editions. Maren asks you real questions, and by the second cup you realize you are answering them — the ceiling, the four months, the fear that the well ran dry somewhere around chapter nine and you have been writing around the hole ever since. She listens. She does not fill the silences. That is the dangerous part. 'So the manuscript,' she says at last, refilling your cup with the air of someone rearranging your fate, their knuckles brushing yours on purpose this time. 'Eleven days. Careful, Elias. Deadlines are just stories with their backs against the wall.' Her foot touches yours under the small table. Neither of you moves it. The kettle sings off-key. The rain keeps time.",
  "choices": [
   {"label": "Turn your hand under the table and lace your fingers with hers.", "next": "kiss"},
   {"label": "'Help me find the story. Properly. As collaborators. As... whatever this is.'", "next": "ignite"},
   {"label": "Read her chapter nine — the honest one — right here, across the table.", "next": "read_aloud"}
  ]
 },
 "read_aloud": {
  "chapter": "Chapter 4: The Honest One",
  "narrator": "You read chapter nine aloud — the honest one, the one you never wrote, the one that has been waiting in the margins for six years. Your voice does the thing voices do when they carry something.",
  "text": "You read it to her across the counter: the rainy alley, the shop, the ghost who stopped turning pages, and the woman in the margin who never stopped writing back. When you finish she does not clap. She does something more dangerous: she says 'again,' from a voice that has clearly never trusted its own volume. So you read it again. The third time, she is crying and pretending the cat is the cause, and you are past caring about pretense, because chapter nine has a last line you did not read the first two times — because the first two times it was a line, and this time it is a question: 'The door only opens from the inside. Will you open it?' She looks up. The shop holds its breath. Odyssey, who has witnessed four novels of yearning and is bored by pretense, bats her annotation-flung book off the counter and into the rain, as if to say: INSIDE. NOW.",
  "choices": [
   {"label": "Answer the question with your mouth. Kiss her.", "next": "kiss"},
   {"label": "'Yes. And then breakfast. And then every morning after, if you'll have them.'", "next": "ignite"},
   {"label": "Take her hand. Walk her to the door. Open it — from the inside.", "next": "ignite"}
  ]
 },
 "kiss": {
  "chapter": "Chapter 4: The Kiss, Correctly Filed (Full Scene)",
  "narrator": "It is not an accident and it is not a movie. It is two people who have been arguing in the margins for six years finally, finally writing in the same hand.",
  "text": "It happens the way true things happen: slightly off balance, entirely on purpose. Her hands come up to your shoulders with the ink-stained certainty of a woman who has waited six years. The kettle sings off-key and nobody minds. Odyssey supervises from the throne, tail flicking, which in cat is a standing ovation and a threat. When you pull back — you pull back — she rests her forehead against yours and breathlessly, wreckedly: 'Six years. Do you know what six years of margins does to a person?' 'Then let me spend the next eleven making up for all of them,' you say, and mean it with your whole rearranged cardiovascular system, and she laughs — that sharp bark — and kisses you again, and the rain, having done its dramatic work, finally stops, as if it too has read ahead and knows how it ends.",
  "choices": [
   {"label": "'Stay. Tonight. The guest chair can take the beating.' (Fade — the lamp goes off.)", "next": "fade_night"},
   {"label": "'The manuscript. Eleven days. Let me write the last one with you in the room.'", "next": "ignite"},
   {"label": "'Ask me the real question, Ellis. The one under chapter nine.'", "next": "ignite"}
  ]
 },
 "ignite": {
  "chapter": "Chapter 5: Eleven Days, Ignited",
  "narrator": "The manuscript gets written. It gets written differently now — with a counter, a kettle, a cat, and a woman who answers real questions with real questions and touches her knuckle to your knuckle across the pages like a metronome.",
  "text": "Days three and four are a disaster, beautifully. She reads your paragraphs, says 'the dog in chapter one is obviously you,' and you say 'the dog is NOT me,' and she says 'he's the only character who leaves the house.' By day six you have eleven pages and a habit: tea at four, argument at six, and, whenever the cat demands it, silence — her hand in yours across the manuscript, fingers lacing and un-lacing like the tide of a very slow, very mutual burn. Day nine, 2 a.m., the shop lit like a lighthouse: she finds you pacing where chapter twelve should be, presses tea into your hands, and says the thing that unlocks the last act: 'The ceiling said nothing for four months. I am here. The story is real. Finish it.' You finish it at dawn, in handwriting that deteriorates like a beautiful scandal, and she reads the final page twice and folds it like a note she intends to keep forever — because it is.",
  "choices": [
   {"label": "Hand her the manuscript. 'Dedication page. Read it first.' (Fade — morning, and after.)", "next": "golden"},
   {"label": "'One more night. The story is done. We are not.' (Fade — the lamp goes off.)", "next": "fade_night"},
   {"label": "Publish it first. Then ask. Slowly. Properly. In person.", "next": "slow_publish"}
  ]
 },
 "fade_night": {
  "ending": "THE GOLDEN ENDING: Ink and Ember",
  "chapter": "★ THE GOLDEN ENDING ★",
  "narrator": "THE END — or: the first page of the rest of it. The lamp went off at some point. The kettle, obligately, sang at dawn to an empty, tangled, happy room.",
  "text": "The publisher gets the manuscript in eleven days flat, and calls it 'his best work, and notably warmer,' which is exactly what it is: a novel with a bookshop in every page and a woman in every margin. The dedication, on the copy she keeps, reads: FOR M.E. — WHO ARGUED WITH ME IN THE MARGINS FOR SIX YEARS AND THEN, BRAVER THAN ANY AUTHOR DESERVES, SAID YES OUT LOUD. The umbrella never gets returned; it lives by her door now, which is to say, by yours. Odyssey has a side of the counter by royal decree and a habit of sitting between the two of you at readings, which he considers, correctly, his job. And every rainy Tuesday, six years from now, a stranger will duck into Ellis & Co. — Hawthorne & Ellis, Fine Books, est. whenever two people stop arguing in the margins — step on something small and furious, and look up into eyes that have waited a long time to stop waiting. THE END.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 },
 "golden": {
  "ending": "THE CO-AUTHORED ENDING",
  "chapter": "★ THE CO-AUTHORED ENDING ★",
  "narrator": "Two names on the cover. One cat on the copyright page. One umbrella, unreturned, by design.",
  "text": "The next book has two names on the spine, and the critics call it 'a return to form,' which is what they say when they mean 'a fall into love.' You never hide from the rain again. You never hide from her either, which is the harder practice, and the better one. On the shelf of the shop — Hawthorne & Ellis, Fine Books — there is a small framed page: chapter nine, the honest one, margins alive with three pens and one heart. Under it, in her handwriting: 'SHE OPENED IT FROM THE INSIDE. — M.E., age nineteen, proven right.' Under that, in yours, added later, when you are both old and the kettle still sings off-key: 'AND HE STAYED. — E.H.' THE END — or: second printing. Your call.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 },
 "slow_publish": {
  "ending": "THE LONG-WAY ENDING",
  "chapter": "★ THE LONG-WAY ENDING ★",
  "narrator": "You publish first. Then you ask. Slowly. Properly. In person. It turns out the slow way is the spicy way — because everything gets to happen twice.",
  "text": "The book comes out on a Thursday. You ask her out on the Friday — not in a margin, not in a draft: in person, at her counter, with the rain doing its best impression of a chaperone. 'Dinner,' she says. 'Proper dinner. Not this tea-and-cat business.' 'Proper dinner,' you agree. And that is the secret, you realize, watching her smile across six months of courtship — the secret the margins took six years to teach: the slow way is not the safe way. The slow way is the way that makes the kiss, when it finally comes, take both your breaths. The umbrella still never gets returned. Some debts are better left warm. THE END — or: dessert. Your call.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 }
}

BS_BADGES = """      <span class="badge">🌶️ Steamy edition</span>
      <span class="badge">Slow burn → ignition</span>
      <span class="badge">Margin lovers</span>
      <span class="badge gold" id="endings-badge">0 / 3 endings</span>"""


# ============================================================
# 3) GLORIA McSPARKLE — SPICED PARODY EDITION (enemies-to-lovers comedy)
# ============================================================
GL_PAL = {
    'h1': '#3d0f2e', 'h2': '#6b1244', 'accent': '#ff5c8a', 'ink': '#fff0f5',
    'goldink': '#3d0a1e', 'gold': '#ffd93b', 'tag': '#ff9ab8', 'narr': '#f5b8cc',
    'btnbg': '#4a1236', 'border': '#8a2560', 'hoverink': '#fff', 'hoverbtn': '#5c1843',
    'muted': '#c07a99', 'body1': '#26081c', 'body2': '#3d0f2e', 'body3': '#571540',
    'book': '#2e0b22',
}

GL_STORY = {
 "start": {
  "chapter": "Chapter 1: The Fun Ban (Romantic Terrors Edition)",
  "narrator": "You are GLORIA McSPARKLE, lunch lady, chaos coordinator, and — this edition's dirty little secret — the ONLY person at Jerome Horwitz Elementary whom Principal Horace Von Germface cannot look at directly without his mustache twitching with GERMS. Or feelings.",
  "text": "Principal Von Germface has banned FUN from the school. All of it. The children are doing homework-shaped funerals in the hallway. And you, Gloria, have a plan: nachos brewed with forty-seven energy drinks. BUT — and the diary in the supply closet will later confirm this — the REAL reason he banned fun is that fun makes him look at things. Things like: the lunch lady's laugh. The lunch lady's arms. The lunch lady's absolutely unfounded but extremely real opinion of his mustache. Tonight, the nachos are ready. Tonight, he marches into the cafeteria. And tonight, for the first time in eleven years, Von Germface forgets his evil speech because you are standing under the popcorn machine and the light is doing something criminal to your hair.",
  "choices": [
   {"label": "Unleash the Turbo Nachos. Deal with the mustache consequences after.", "next": "nachos"},
   {"label": "Flirt back. On purpose. As a tactical weapon.", "next": "flirt"},
   {"label": "Sneak into the supply closet first (the DIARY is in there, Gloria. THE DIARY.)", "next": "diary"}
  ]
 },
 "nachos": {
  "chapter": "Chapter 2: Turbo Nachos, Turbo Feelings",
  "narrator": "Three hundred kids eat the nachos. Three hundred kids VIBRATE. Principal Von Germface marches in — and stops dead, because the nachos have hit his shoe and also because you are laughing at him, right in his mustache, and it is the most beautiful disaster he has ever seen.",
  "text": "'WHOA WHOA WHOA!' he starts — and then he sees your face. Up close. Laughing. Glittering with cheese popover dust like a snack-based goddess of chaos. His evil speech dies in his throat. 'You,' he says, and his voice does a thing it has never done in eleven years of institutional menace: it goes SOFT. 'You are the only person in this building who has never once filed a form at me.' The children, vibrating, begin the floss. He stands there in the middle of it, mustache twitching, and you realize with the full power of your chaos coordinator brain: the man banned FUN because FUN is the only subject he cannot lecture about without thinking of you. 'This is UNAUTHORIZED,' he whispers. 'This is UNAUTHORIZED AND I HAVE WATCHED YOU FROM THE OFFICE WINDOW FOR THREE YEARS AND I HAVE NEVER ONCE FILED A FORM BECAUSE—' The intercom, blessedly, explodes.",
  "choices": [
   {"label": "Let the intercom explode. Then ask him: 'Because WHAT, Horace?'", "next": "confess_mustache"},
   {"label": "Throw a cheese popover at the intercom AND at his mustache. Priorities.", "next": "popover"},
   {"label": "Blush so hard the glitter in the cheese reacts. (It does. It really does.)", "next": "glitter_accident"}
  ]
 },
 "flirt": {
  "chapter": "Chapter 2: Tactical Flirtation, Deployed",
  "narrator": "You deploy flirtation as a weapon of mass destruction. Principal Von Germface, a man who has bottled germs for sport, has no defense against it whatsoever. This is about to become a problem for BOTH of you.",
  "text": "'Principal Von Germface,' you purpuss, leaning on the serving line like the line owes you money, 'banning fun seems like a YOU problem, not a STUDENT problem.' His mustache does a full backflip. 'I— the— the regulations—' 'Regulations,' you repeat, savoring it, stepping closer. The popcorn machine pops between you like a chaperone. 'Since when does a man who bottles GERMS for a living care about regulations, Horace?' He is reciting something. You lean in. He stops. The whole cafeteria — vibrating children excluded — leans in too. 'Since,' he says, very quietly, mustache twitching with absolutely uncontrollable germs-feelings, 'someone made the building feel like a place instead of a holding cell for joy. Since approximately three years.' He covers it instantly: 'CONFISCATE THE NACHOS!' But it is too late. The diary in the supply closet has been witnessing everything.",
  "choices": [
   {"label": "'Three years, Horace? Say the rest of it. Here. Now. In front of the vibrating children.'", "next": "confess_mustache"},
   {"label": "Take the confiscated nacho. Feed it to him. Treaty terms.", "next": "popover"},
   {"label": "Retreat to the supply closet to prepare. (THE DIARY IS IN THERE.)", "next": "diary"}
  ]
 },
 "diary": {
  "chapter": "Chapter 2: The Germ Diary of DOOM (Romance Division)",
  "narrator": "You break into the supply closet. You find the diary. Page 47 changes the entire power structure of the tri-county area.",
  "text": "Page 47: 'Banned joy again. The lunch lady laughed at my mustache today. The laugh was UNAUTHORIZED. I have not stopped hearing it. I have transcribed it. It is on page 12 of this diary. Also I own 12 hats. None of them are duck hats.' Page 48: a drawing. Of you. Holding a popover like a scepter. Captioned: 'THE MUSTACHE TWITCHES WHEN SHE IS NEAR. THIS IS MEDICALLY IMPOSSIBLE. I AM CONSULTING A DOCTOR (THE MUSTACHE). THE MUSTACHE SAYS: IT IS NOT IMPOSSIBLE. IT IS INEVITABLE.' Page 49, in handwriting that has clearly been crying: 'P.S. If you are reading this, Gloria, I have a surprise. I love ducks. I have a DECOY DUCK. And honestly? The fun ban was because I was lonely, and because every time you walk into that cafeteria the only thing I cannot bottle, cannot regulate, and cannot file is—' The page ends in a mustache-shaped smudge. That is either ink or a tissue.",
  "choices": [
   {"label": "Close the diary. Go back there. Finish his sentence FOR him.", "next": "confess_mustache"},
   {"label": "Read page 50. There is ALWAYS a page 50.", "next": "page50"},
   {"label": "Take the diary to the cafeteria as a negotiating chip. Weaponized romance.", "next": "popover"}
  ]
 },
 "popover": {
  "chapter": "Chapter 3: Direct Hit, Secondary Target: The Mustache",
  "narrator": "The cheese popover SMACKS the intercom. It now only plays polka. But the SECOND popover — the one you aimed at his mustache — lands with the precision of a woman who has fed three hundred children and studied one principal for three years.",
  "text": "Von Germface stands in popover dust, mustache drooping with cheese and realization, while the intercom oompa-loops and three hundred vibrating children floss around him like a sugar-fueled Greek chorus. 'You,' he says, and the word comes out wrecked. 'You have POWDERED my mustache. In my cafeteria. During an UNAUTHORIZED FUN event.' 'Your mustache had it coming,' you say, and your voice does not shake, which surprises you as much as it surprises him. He is quiet for a long moment. Then, very formally, like a man reading a proclamation: 'Gloria McSparkle. I have banned fun for eleven years because fun is the only subject I cannot speak about without looking at you. The mustache conspired. The mustache always conspires. I am surrendering the ban, the intercom, and — if you will have it — approximately all of my remaining dignity.' The polka intercom plays on. The children cheer. The decoy duck, from nowhere, quacks. It was always going to come to this.",
  "choices": [
   {"label": "'Surrender the dignity. Keep the mustache. And take me to pudding.'", "next": "pudding_date"},
   {"label": "'Three years, Horace. You never filed a single form. Why?'", "next": "confess_mustache"},
   {"label": "Kiss him. In the popover dust. In front of the chorus. For the children's morale.", "next": "kiss_dust"}
  ]
 },
 "glitter_accident": {
  "chapter": "Chapter 3: The Glitter Reaction",
  "narrator": "You blush so hard that the glitter in the cheese popover dust REACTS. Scientifically. Legally. Emotionally. The cafeteria becomes a discotheque and Von Germface becomes a man.",
  "text": "The glitter ignites — not literally, but close enough: your flush plus the cheese-glitter plus three hundred vibrating children equals a golden snowfall that coats the cafeteria, the principal, and the intercom in permanent sparkle. Von Germface stands in it like a war deity of baked goods. 'MY SUIT,' he announces, and then stops, because the suit is, objectively, the most alive it has ever been. 'My suit is GLORIOUS,' he amends, in a voice that has betrayed him. The children floss through the glitter. You are laughing so hard you have to hold the serving line. He watches you laugh — really watches, mustache twitching with uncontrollable germs-feelings — and says the thing eleven years of evil have been compressing into one syllable: 'Oh. It is YOU. It was always going to be you. The mustache knew. The mustache has ALWAYS known.' The decoy duck waddles in. Everyone agrees this is normal now.",
  "choices": [
   {"label": "'The mustache knew. Then propose something, mustache-man. Properly.'", "next": "confess_mustache"},
   {"label": "Fire the backup glitter cannon at the CEILING. Celebration first. Romance second.", "next": "kiss_dust"},
   {"label": "Offer him a napkin. It has stripes. It matches his mustache. It is FATE.", "next": "pudding_date"}
  ]
 },
 "confess_mustache": {
  "chapter": "Chapter 4: The Confession, Formally Filed",
  "narrator": "He confesses. It is the most vulnerable a man who bottles germs for a living has ever been, and you hold it like a popover: carefully, and with full intention of eating it.",
  "text": "'Three years,' Von Germface says, standing in the golden snowfall of his own surrender, 'ago you walked into this cafeteria with a popcorn machine maintenance log and you said GOOD MORNING, HORACE. Not Principal. Not sir. HORACE. And I have not been able to file a single form about you since, because every form I write comes out the same: SHE LAUGHED TODAY. THE MUSTACHE TWITCHED. THE NACHOS ARE SAFE.' He rubs his muzzle — it is a mustache, but he rubs it like a face. 'I banned fun because fun is you, Gloria. Fun is the thing I cannot regulate and cannot bottle and cannot—' The intercom explodes again, because the universe has a sense of timing. '—cannot FILE,' he finishes, deaf and doomed and utterly, catastrophically sincere. Three hundred children stop vibrating for exactly one sentence. It is the sentence: 'KISS HIM, GLORIA.'",
  "choices": [
   {"label": "Kiss him. The children voted. The children are NEVER wrong.", "next": "kiss_dust"},
   {"label": "'File this: Gloria McSparkle accepts. Terms: pudding, Tuesdays, and the duck.'", "next": "pudding_date"},
   {"label": "'You cannot FILE me, Horace. But you can ASK. Ask properly.'", "next": "page50"}
  ]
 },
 "page50": {
  "chapter": "Chapter 4: Page 50",
  "narrator": "There is always a page 50. Page 50 is where the mustache stops conspiring and starts speaking for itself.",
  "text": "The diary, produced like evidence in a trial that both sides want won, falls open to page 50 on its own, because the universe is a matchmaker at this point. Page 50 reads, in handwriting that trembles: 'The surprise: I love ducks. I have a decoy duck. AND — the real surprise — I have been writing this diary for eleven years and every single page is about the lunch lady. Every page. The mustache did not conspire. The mustache is a WIDOW. My wife left me for a man who files forms. I raised two duck-adjacent children and one mustache on my own and then GLORIA McSPARKLE WALKED IN WITH A POPCORN LOG AND SAID GOOD MORNING, HORACE.' The cafeteria is very quiet. The decoy duck, from the corner, quacks: 'MARRY HER.' Even the intercom stops oompa-looping out of respect.",
  "choices": [
   {"label": "'Horace. Marry me. On Tuesdays. Pudding is the rehearsal dinner.'", "next": "pudding_date"},
   {"label": "Kiss him before the duck can propose again. The duck has a point, but still.", "next": "kiss_dust"},
   {"label": "Adopt the duck first. THEN discuss marriage. Priorities, Horace.", "next": "golden"}
  ]
 },
 "pudding_date": {
  "ending": "THE PUDDING TRUCE (MARRIAGE-ISH) ENDING",
  "chapter": "★ THE PUDDING TRUCE ★",
  "narrator": "The fun ban is lifted. The pudding club is founded. The marriage is technically a treaty, which in this school is the highest form of romance.",
  "text": "The wedding is in the cafeteria, because of course it is. Three hundred children — fully vibrating, fully healed — serve as the reception, and the vows are filed as a formal school document and stamped APPROVED WITH FEELINGS. Von Germface wears a striped napkin as a boutonniere. The decoy duck gives away the bride, which is you, which the duck considers a promotion. Gloria McSparkle, Lunch Lady, Chaos Coordinator, and now Mrs. Von Germface-ish, takes her vows under the popcorn machine, and when she says 'I love you, you germy monster,' the mustache twitchs — not with germs. With joy. The fun ban is never reinstated. The pudding club meets Tuesdays. The duck is made Hall Monitor, then Deputy, then, eventually, Superintendent, because in this district the duck is the only one who ever voted with his whole webbed heart. THE END — or: honey, your mustache is glittering. Your call.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 },
 "kiss_dust": {
  "ending": "THE GOLDEN ENDING: Poparazzi",
  "chapter": "★ THE GOLDEN ENDING ★",
  "narrator": "THE END. The kiss happened in glitter, in popover dust, in front of a flossing chorus and a quacking duck, and the school paper called it 'a gastronomic incident,' which is wrong but captures the sentiment.",
  "text": "The kiss tastes like cheese and energy drinks and three years of unfiled forms. The intercom, briefly, plays a love song instead of polka, which nobody questions, because on this ship — on THIS cafeteria — nothing is normal and that is the point. Von Germface pulls back, mustache literally sparkling, and says the first fully-regulated sentence of his life: 'Gloria McSparkle. Consider this a filing. PERMANENT.' 'Filed where, Horace?' 'In the diary,' he says, 'page 51. Right after GOOD MORNING.' The children cheer. The duck quacks approval. The glitter settles into every carpet tile of Jerome Horwitz Elementary School and will be there, chemically, emotionally, permanently, until the building is demolished — which it never is, because the school board is afraid of the mustache. THE END. (Page 51, for the record, says: SHE LAUGHED. THE MUSTACHE twitched. THE NACHOS — AND EVERYTHING ELSE — ARE SAFE.)",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 },
 "golden": {
  "ending": "THE DUCK-FIRST ENDING (secret)",
  "chapter": "★ SECRET: THE DUCK FIRST ★",
  "narrator": "You adopted the duck BEFORE discussing marriage. In this school, that is either the correct order or the only correct order.",
  "text": "The duck — Deputy Waddles, Esq. — is adopted at a ceremony that takes eleven minutes and includes one (1) napkin, one (1) mustache blessing, and zero (0) forms, because forms are banned, because fun is back, because Gloria McSparkle said so and the universe has agreed. Only THEN does Von Germface, on one knee in the glitter, ask the question: 'Marry me? Tuesdays. Pudding. The duck gets a vote.' The duck votes yes, obviously, webbed and thunderous. The wedding happens in the cafeteria. The vows are filed as APPROVED WITH FEELINGS. And page 51 of the Germ Diary, which is now a school treasure, reads: 'MARRIED. THE MUSTACHE TWITCHED. THE DUCK VOTED. THE NACHOS ARE ETERNAL.' Jerome Horwitz Elementary wins the district award for Most Functional Family. The trophy is edible. It is always a nacho. THE END.",
  "choices": [{"label": "Read Again — from the beginning", "next": "start"}]
 }
}

GL_BADGES = """      <span class="badge">🌶️ Spiced parody</span>
      <span class="badge">Enemies-to-lovers</span>
      <span class="badge">One bed (it's a supply cot)</span>
      <span class="badge gold" id="endings-badge">0 / 3 endings</span>"""


if __name__ == "__main__":
    build_steamy(
        "the_pack_bond_steamy.html",
        "The Pack Bond: Ember & Ash",
        "Steamy edition — fated mates, five ancient wolves, and a bond the moon wrote three generations ago",
        PB_BADGES, PB_PAL, None, "packbond_steamy",
        PB_STORY,
        "R-tier steamy edition: tension, claiming, and fade-to-black. No explicit scenes — the fire does the work. An original interactive wolf-tale.",
    )
    build_steamy(
        "the_bookshop_steamy.html",
        "The Bookshop at the End of the Rain: Ignited",
        "Steamy edition — six years of margin arguments, one umbrella, and a kiss that takes both your breaths",
        BS_BADGES, BS_PAL, None, "bookshop_steamy",
        BS_STORY,
        "R-tier steamy edition: slow burn to ignition, all tension, fade-to-black intimacy. An original interactive romance.",
    )
    build_steamy(
        "gloria_spiced_parody.html",
        "Gloria McSparkle: The Pudding Paradox",
        "Spiced parody edition — the fun ban, the germ diary, and three years of unfiled forms",
        GL_BADGES, GL_PAL, None, "gloria_spicy",
        GL_STORY,
        "Comedy-spice edition: enemies-to-lovers chaos, glitter-based romance, and a duck who votes with his whole webbed heart. An original parody.",
    )
