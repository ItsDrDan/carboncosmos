#!/usr/bin/env python3
"""Carbon Cosmos! is the CHEM 3B sister of Mole-ky Way! and runs on the same engine.
This script rebuilds index.html from ../molekyway/index.html, so an engine fix made in Mole-ky Way!
can be carried over by running it again:   python3 tools/port-from-molekyway.py
Then run:  node tools/build-snapshot.js   and   node tools/check.js
Everything that is different in this game (names, 17 planets, Captains, story, tour, wording) is in this file.
Every replacement is checked: if the engine changes so that one no longer matches, the script stops and says which."""
import re, os, sys, io
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, '..', 'molekyway', 'index.html')
s = io.open(SRC, encoding='utf8').read()

def r(old, new, n=1):
    global s
    c = s.count(old)
    if (n is None and c < 1) or (n is not None and c != n):
        sys.exit('port: expected %s of %r, found %d' % (n, old[:70], c))
    s = s.replace(old, new)
def rx(pat, new, n=1, flags=0):
    global s
    s, c = re.subn(pat, lambda m: new(m) if callable(new) else new, s, flags=flags)
    if (n is None and c < 1) or (n is not None and c != n):
        sys.exit('port: expected %s of /%s/, found %d' % (n, pat[:70], c))

# ---- keep the offline snapshot out of the way (build-snapshot.js writes this game's own)
SNAP = '/*BANK-SNAPSHOT-START (written by tools/build-snapshot.js; do not edit by hand)*/\nwindow.BANK_SNAPSHOT={videos:{},items:[]};\n/*BANK-SNAPSHOT-END*/'
OUT = os.path.join(ROOT, 'index.html')
if os.path.exists(OUT):   # keep this game's own offline questions when the port is run again
    m = re.search(r'/\*BANK-SNAPSHOT-START[\s\S]*?/\*BANK-SNAPSHOT-END\*/', io.open(OUT, encoding='utf8').read())
    if m: SNAP = m.group(0)
rx(r'/\*BANK-SNAPSHOT-START[\s\S]*?/\*BANK-SNAPSHOT-END\*/', lambda m: SNAP)

# ---- header comment
rx(r'<!-- =+\n MOLE-KY WAY![\s\S]*?=+ -->', '''<!-- ============================================================================
 CARBON COSMOS!  (CHEM 3B space-shooter review; sister game of Mole-ky Way!)
 THIS FILE IS BUILT: tools/port-from-molekyway.py makes it from ../molekyway/index.html (the engine),
 then tools/build-snapshot.js writes the offline questions. Change this game's own names, planets, Captains,
 story and tour in the port script, not here; change the engine in Mole-ky Way! and run the port again.
 An original arcade study game: fly the S.S. Avogadro from planet to planet, one planet per CHEM 3B unit
 (the 17 Study Hub units), blast the Scrambler carrying the right answer, then beat Lord Entropy.
 QUESTIONS come from the shared question bank (questionbank/qb.js),
   QB.get({course:'3B', chapters:['3B-<n>'], types:['mc','number','text']}), graded with QB.check.
   The boss and Flight School use the Final Boss 3B items in that bank (bank 'final-exam-3b').
 Deep links: ?planet=6 (start that unit's mission), ?boss=1, ?school=1, ?exam=1-8.
============================================================================ -->''')

# ---- names
r('<span class="a">Mole-ky</span> <span class="b">Way!</span>', '<span class="a">Carbon</span> <span class="b">Cosmos!</span>')
r('Mole-ky Way', 'Carbon Cosmos', None)
r('molekyway', 'carboncosmos', None)
r('CHEM 3A', 'CHEM 3B', None)
r("const COURSE='3A';", "const COURSE='3B';")
r("'final-exam-3a'", "'final-exam-3b'", None)
r('3A-', '3B-', None)
r("const PLAYLIST='PLEaxsqCAZKoAvzESG5KwkzeNLHWl0ElL9';", "const PLAYLIST='PLEaxsqCAZKoCKsxdsJLMbZTqSuBQF2z2f';")
r("const GAME_ICON='🚀';", "const GAME_ICON='🧬';")
r('🚀 Space Review • ItsDrDan', '🧬 Space Review • ItsDrDan')

# ---- 17 planets, one per CHEM 3B Study Hub unit (titles match games/data/hub.js)
P = [('Functiona', 'Organic Compounds: Structure & Functional Groups', '#9fd8a8', '#3f9a5a', 0),
     ('Alkara', 'Alkanes, Alkenes, and Alkynes', '#c9c2b4', '#7d7462', 0),
     ('Benzara', 'Aromatic Compounds', '#d9b3f0', '#8a4fc0', 1),
     ('Hydroxa', 'Alcohols, Phenols, Thiols, and Ethers', '#9fd6f5', '#2f86c4', 0),
     ('Carbonyla', 'Aldehydes and Ketones', '#ffc28a', '#dc7a2a', 0),
     ('Chiralis', 'Chirality', '#c4c9f7', '#5a63c9', 1),
     ('Estera', 'Carboxylic Acids and Esters', '#ffb3c1', '#d4526e', 0),
     ('Aminara', 'Amines and Amides', '#a9c4ff', '#3f63c7', 0),
     ('Saccharon', 'Carbohydrates', '#ffe39a', '#dba520', 1),
     ('Lipidia', 'Lipids', '#f7dc8c', '#c99a1c', 0),
     ('Peptida', 'Amino Acids and Proteins', '#f5a8d0', '#c2508f', 0),
     ('Enzymos', 'Enzymes and Vitamins', '#a8e6cf', '#2f9c7a', 1),
     ('Helixa', 'Nucleic Acids and Protein Synthesis', '#8fd3e8', '#2a7fa6', 0),
     ('Glycolys', 'Carbohydrate Metabolism', '#ffcf99', '#e08a33', 0),
     ('Mitochon', 'Metabolism and Energy', '#ff9f8f', '#cf4f45', 1),
     ('Ketona', 'Lipid Metabolism', '#e6d08a', '#a8862a', 0),
     ('Ureon', 'Amino Acid Metabolism', '#b6e08a', '#5c9a34', 1)]
def tint(h, t):   # mix a color toward white for the tile background
    v = [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join('%02x' % round(x + (255 - x) * t) for x in v)
rows = [" {ch:%d,name:'%s',title:'%s',c1:'%s',c2:'%s',mb:'%s',ma:'%s',ring:%d}" % (i + 1, n, t, c1, c2, tint(c1, .72), tint(c2, .35), g) for i, (n, t, c1, c2, g) in enumerate(P)]
rx(r'/\* One planet per CHEM 3B chapter[^\n]*\n', '/* One planet per CHEM 3B unit (the 17 units of the Study Hub: titles match games/data/hub.js). c1/c2 = planet colors, mb/ma = card colors. */\n')
rx(r'const PLANETS=\[\n[\s\S]*?\}\];', 'const PLANETS=[\n' + ',\n'.join(rows) + '];')
r("const DECO=['','band','crater','glow','crystal','dots','crater','spike','cloud','wave','volcano','hill','band','wave','glow'];",
  "const DECO=['','dots','band','crystal','wave','glow','crystal','hill','cloud','dots','glow','band','spike','wave','volcano','glow','crater','hill'];")

# ---- Captains: [name, taunt (that unit's most common mistake), line when beaten]
CAPS = [('Mislabel', 'An –OH on a carbon? I call that an ether.', 'Fine. R–OH is an alcohol. R–O–R is an ether.'),
        ('Overbond', 'Five bonds on one carbon. Why stop at four?', 'Four bonds on every carbon. Always four.'),
        ('Flatline', 'Benzene is just three plain double bonds.', 'Six electrons shared around the ring. That is why it is so stable.'),
        ('Dryspell', 'Alcohols cannot hydrogen bond.', 'The O–H group hydrogen bonds. That is why alcohols boil so high.'),
        ('Swapper', 'A C=O at the end of the chain is a ketone.', 'End of the chain: aldehyde. Middle of the chain: ketone.'),
        ('Mirror', 'A mirror image is always the same molecule.', 'A carbon with four different groups has a different mirror image.'),
        ('Sourpuss', 'An acid plus an alcohol makes an ether.', 'An acid plus an alcohol makes an ester and water.'),
        ('Neutral', 'Amines are acids. They give away H⁺.', 'Amines are bases. The nitrogen takes an H⁺.'),
        ('Sugarcoat', 'Starch and cellulose are the same thing.', 'Starch has α links. Cellulose has β links.'),
        ('Greaser', 'Saturated fats are full of C=C double bonds.', 'Saturated means no C=C. Unsaturated fats have them.'),
        ('Unfold', 'Primary structure is the folded shape.', 'Primary structure is the order of the amino acids.'),
        ('Jam', 'An enzyme is used up by its reaction.', 'An enzyme comes out unchanged and works again.'),
        ('Typo', 'In DNA, A pairs with G.', 'A pairs with T. G pairs with C.'),
        ('Detour', 'Glycolysis cannot run without oxygen.', 'Glycolysis needs no oxygen: glucose to 2 pyruvate, 2 ATP net.'),
        ('Blackout', 'Most ATP is made in glycolysis.', 'Most ATP comes from the electron transport chain.'),
        ('Slick', 'Beta oxidation builds fatty acids.', 'Beta oxidation breaks fatty acids into acetyl-CoA.'),
        ('Hoarder', 'The body stores its extra nitrogen as ammonia.', 'The liver turns ammonia into urea.')]
q = lambda t: t.replace("'", '’')
rx(r"const CAPS=\{1:\[[\s\S]*?\]\};", 'const CAPS={' + ','.join("%d:['%s','%s','%s']" % (i + 1, q(a), q(b), q(c)) for i, (a, b, c) in enumerate(CAPS)) + '};')

# ---- story: one panel per freed planet, and the ending. No painted story pictures yet.
STORY = ['The Scramblers had swapped every label on Functiona. With each functional group named again, the chemists can tell an alcohol from an ether.',
         'The carbon chains of Alkara are straight again. Every carbon has four bonds, and every chain has its right name.',
         'The rings of Benzara hold steady again, with six electrons shared around each one.',
         'The springs of Hydroxa flow again. With their O–H groups back, the alcohols mix with water as they should.',
         'On Carbonyla every C=O is back in place: aldehydes at the end of a chain, ketones in the middle.',
         'The mirrors of Chiralis are sorted. Left-handed and right-handed molecules can be told apart again.',
         'The orchards of Estera smell of fruit again. Acids and alcohols join into esters, and water leaves.',
         'The nitrogen of Aminara is back at work. Amines take up H⁺ again, and amides hold firm.',
         'The sugar fields of Saccharon are linked the right way: α links for starch, β links for cellulose.',
         'The membranes of Lipidia close up again, with water-loving heads outside and tails inside.',
         'The proteins of Peptida fold back into shape, one amino acid after another in the right order.',
         'The workshops of Enzymos reopen. Each enzyme fits its substrate and is ready to work again.',
         'The libraries of Helixa can be read again. A pairs with T, G pairs with C, and the code builds its proteins.',
         'The glucose mills of Glycolys turn again: one glucose in, two pyruvate out.',
         'The power stations of Mitochon hum again. Electrons flow down the chain, and ATP is made.',
         'On Ketona, fatty acids are broken down two carbons at a time again.',
         'On Ureon, nitrogen leaves safely as urea, and the carbon skeletons go on to make energy.']
END = 'Lord Entropy’s storm breaks apart. Seventeen worlds shine in order again, and the Carbon Cosmos has a new guardian: you. Entropy never rests, so keep practicing.'
rx(r"const STORY=\{1:'[\s\S]*?'\};", 'const STORY={' + ','.join("%d:'%s'" % (i + 1, q(t)) for i, t in enumerate(STORY)) + ",end:'" + END + "'};")
r("const STORY_ART='1 2 3 4 5 6 7 8 9 10 11 12 13 14 end'.split(' ');", "const STORY_ART=[];   /* no painted story pictures yet: list their keys here when assets/story-<key>.webp exist */")
r("'Fourteen planets. Each one runs on a rule of chemistry.'", "'Seventeen worlds. Each one builds the molecules of life.'")
r("'The Scramblers mixed up the units, the atoms and the formulas. Nothing works the way it should.'", "'The Scramblers mixed up the functional groups, the sugars and the enzymes. Nothing works the way it should.'")
r("[1,4,7,10,13].forEach((c,i)=>act({k:'planet'", "[1,5,9,13,17].forEach((c,i)=>act({k:'planet'")

# ---- planet pictures: none are painted yet, so the game draws its planets and asks for no missing files.
#      When assets/planet-<n>.webp exist, list their numbers in PLANET_ART below.
r("const FB={};", "const PLANET_ART=[];   /* planet numbers that have a painted picture assets/planet-<n>.webp */\nconst hasP=src=>!/^planet-/.test(src)||PLANET_ART.indexOf(+src.slice(7))>=0,pArt=ch=>PLANET_ART.indexOf(+ch)>=0?`<img class=\"art\" src=\"assets/planet-${ch}.webp\" alt=\"\" width=\"112\" height=\"112\" onerror=\"this.remove()\">`:'';\nconst FB={};")
r("const icon=(key,src,svg,locked)=>{FB[key]=svg;return `<img", "const icon=(key,src,svg,locked)=>{FB[key]=svg;if(!hasP(src))return svg+(locked?'<span class=\"lk\">🔒</span>':'');return `<img")
r("function pimg(src){if(!PIMG[src]){", "function pimg(src){if(!hasP(src))return NOIMG;if(!PIMG[src]){")
r("const PIMG={};", "const PIMG={},NOIMG={complete:false,naturalWidth:0};")
r('<img class="art" src="assets/planet-${M.ch}.webp" alt="" width="112" height="112" onerror="this.remove()">', '${pArt(M.ch)}', 3)

# ---- readable names for the Final Boss 3B skill tags (finalexam.3b.<tag>) in mission reports
r("const SKNAMES={", "const SKNAMES={acids_esters:'Carboxylic acids and esters',alcohols:'Alcohols, phenols, thiols and ethers',amines:'Amines and amides',aromatic:'Aromatic compounds',carbonyls:'Aldehydes and ketones',carbs:'Carbohydrates',chirality:'Chirality',enzymes:'Enzymes and vitamins',hydrocarbons:'Alkanes, alkenes and alkynes',isomers:'Isomers',lipids:'Lipids',metabolism:'Metabolism',nucleic:'Nucleic acids',properties:'Properties of organic compounds',proteins:'Amino acids and proteins',structure:'Organic structure and functional groups',")

# ---- story scenes: draw a planet that has no painted picture (a shaded ball in the planet's colors, with its ring)
r("if(gi){k2.globalAlpha=Math.min(1,a.g);k2.drawImage(gi,x-r,yy-r,r*2,r*2);k2.globalAlpha=1}}}}",
  "if(gi){k2.globalAlpha=Math.min(1,a.g);k2.drawImage(gi,x-r,yy-r,r*2,r*2);k2.globalAlpha=1}}}\n"
  "     else{const g2=k2.createRadialGradient(x-r*.35,yy-r*.4,r*.08,x,yy,r),ring=half=>{if(!p.ring)return;k2.strokeStyle=hexA(p.c1,.95);k2.lineWidth=Math.max(2,r*.13);k2.beginPath();k2.ellipse(x,yy,r*1.55,r*.38,-.35,half?0:Math.PI,half?Math.PI:2*Math.PI);k2.stroke()};"
  "g2.addColorStop(0,'#ffffff');g2.addColorStop(.28,p.c1);g2.addColorStop(1,p.c2);ring(0);k2.fillStyle=g2;k2.beginPath();k2.arc(x,yy,r,0,7);k2.fill();"
  "if(a.g>.02){k2.fillStyle='rgba(128,132,146,'+Math.min(.85,a.g*.85)+')';k2.fill()}k2.strokeStyle='#1c2550';k2.lineWidth=Math.max(1.5,r*.07);k2.stroke();ring(1)}}")

# ---- no CHEM 3A question templates or chemistry-as-action waves here (GEN stays empty; the engine skips them)
rx(r"const GEN=\{1:\[\[[^\n]*\n", "const GEN={};   /* CHEM 3B has no 🔢 New numbers templates yet */\n")

# ---- exam battles: no fixed Exam 1 / Exam 2 section maps for CHEM 3B yet, so the picker is the final or your own units
rx(r"const EXSETS=\{1:\{name:'Exam 1'[\s\S]*?\n(?=const exSet=)", "const EXSETS={};   /* add {n:{name,chs,label,secs}} here when the CHEM 3B exam outlines are ready */\n")
r("${[1,2].map(n=>`<button type=\"button\" class=\"dd-btn-quiet\" data-set=\"${n}\"", "${Object.keys(EXSETS).map(n=>`<button type=\"button\" class=\"dd-btn-quiet\" data-set=\"${n}\"")
r('<small class="exnote">Exam 1 and Exam 2 battles follow the sections of the real exam, in order, and score each section. Every exam battle includes 🎓 final-exam-level questions.</small>', '<small class="exnote">Every exam battle includes 🎓 final-exam-level questions.</small>')
r('Pick Exam 1, Exam 2, the final or your own chapters, and battle General Disorder.', 'Pick the units on your next exam (or all 17 for the final), and battle General Disorder.')

# ---- counts and wording: 17 planets, "units" not "chapters"
rx(r'\b14 planets\b', '17 planets', None)
rx(r'\ball 14\b', 'all 17', None)
r("()=>freed()>=14]", "()=>freed()>=PLANETS.length]")
r("' of 14)</div>'", "' of '+PLANETS.length+')</div>'")
r("' of 15)</summary>'", "' of '+(PLANETS.length+1)+')</summary>'")
r("' of 15 pictures)</summary>", "' of '+keys.length+' pictures)</summary>")
r("${n} of 14 planets free", "${n} of ${PLANETS.length} planets free") if "${n} of 14 planets free" in s else None
for a, b, n in [("'Chapter '", "'Unit '", None), ('Chapter ${', 'Unit ${', None), ('>Ch ${p.ch}</button>', '>Unit ${p.ch}</button>', 1), ('<small>Ch ${p.ch} · ', '<small>Unit ${p.ch} · ', None),
                ("'Exam battle · Ch '", "'Exam battle · Units '", 1), ("' · chapters '", "' · units '", 1), ("'Chapters '", "'Units '", None),
                ('all 17 chapters', 'all 17 units', None), ('your own chapters', 'your own units', None), ('Tap the chapters on your exam first.', 'Tap the units on your exam first.', 1),
                ('for each chapter', 'for each unit', None), ('Final boss · all chapters', 'Final boss · all units', 1), ('Every chapter at once, then.', 'Every unit at once, then.', 1),
                ('for these chapters', 'for these units', None), ('Which chapters is the class missing?', 'Which units is the class missing?', 1), ('results by chapter and by question', 'results by unit and by question', 1),
                ("· Chapter '", "· Unit '", None), ('All 14 chapters', 'All 17 units', None), ("'<small>🎯 Chapter '", "'<small>🎯 Unit '", 1), ('pick the chapters on your next exam', 'pick the units on your next exam', 1)]:
    r(a, b, n)

r("Fly to Metrica →", "Fly to Functiona →")
r("Fourteen planets, one galaxy, and every rule back where it belongs.", "Seventeen worlds, one galaxy, and every molecule back where it belongs.")
r("h('The fourteen planets')", "h('The seventeen planets')")

# ---- class board: OFF in this game for now. Mole-ky Way!'s board lives in the Class Game's Firebase project
#      (mwboards/<class>), and this game must not write there until Dr. Dan says so. With local:true the board
#      code makes no network request at all; the panel is hidden and the teacher view is off.
r("local:params.get('net')==='local',rows:null", "local:true,rows:null")
r("LB.teach=(()=>{const v=(params.get('teach')||'').toLowerCase();return /^[a-z0-9_-]{2,12}$/.test(v)?v:''})();", "LB.teach='';")
r("</head>", "<style>#boardPanel{display:none!important}</style>\n</head>")

for a, b, n in [('<span>Ch ${p.ch} · ', '<span>Unit ${p.ch} · ', 1), ("textContent='Ch '+chList(chs)", "textContent=(chs.length>1?'Units ':'Unit ')+chList(chs)", 1), ("topic:p?'Ch '+p.ch+' '+p.title", "topic:p?'Unit '+p.ch+' '+p.title", 2),
                ('The hardest Ch ${an.ch} questions', 'The hardest Unit ${an.ch} questions', 1), ('🏅 Ace run · Ch ${p.ch} · ', '🏅 Ace run · Unit ${p.ch} · ', 1), ("+M.p.name+' · Ch '+M.p.ch", "+M.p.name+' · Unit '+M.p.ch", 1)]:
    r(a, b, n)

# ---- one unit or several: "Unit 6" / "Units 9–11"
r("'Units '+chList(S.exam)", "(S.exam.length>1?'Units ':'Unit ')+chList(S.exam)",None)
r("'Units '+cs}", "(S.exam.length>1?'Units ':'Unit ')+cs}")
# ---- many CHEM 3B questions are filed under two units (a sugar's stereochemistry is in units 6 and 9).
#      In an exam battle on units the student picked, show and score the unit that is on their exam.
r("{const c=rawCh(q.raw);if(c)q.ch=c}", "{const c=rawCh(q.raw);if(c)q.ch=c}if(M.kind==='exam'&&!exSet()&&q.raw&&!q.gen&&S.exam.indexOf(q.ch)<0){const c=(q.raw.chapters||[]).map(t=>+((/^3B-(\\d+)$/.exec(t)||[])[1]||0)).find(c=>S.exam.indexOf(c)>=0);if(c)q.ch=c}")

# ---- reference panel and tour
rx(r"const REFERENCE=\[\n[\s\S]*?\]\];", '''const REFERENCE=[
 ['How to fly','Tap an answer (or a Scrambler) to aim. Tap it again, or tap <b>🚀 Fire!</b>, to shoot. Keys: 1–5 aim, Enter fires.'],
 ['Bonds','Carbon makes 4 bonds, nitrogen 3, oxygen 2, hydrogen and the halogens 1.'],
 ['Functional groups','Alcohol R–OH · ether R–O–R · aldehyde R–CHO · ketone R–CO–R · carboxylic acid R–COOH · ester R–COO–R · amine R–NH<sub>2</sub> · amide R–CONH<sub>2</sub>'],
 ['Alcohol oxidation','1° alcohol → aldehyde → carboxylic acid. 2° alcohol → ketone. 3° alcohol: no reaction.'],
 ['Making and breaking','Acid + alcohol ⇌ ester + water. Acid + amine → amide + water. Hydrolysis runs them backward.'],
 ['Base pairs','DNA: A–T and G–C. RNA uses U in place of T.']];''')
rx(r"const TOUR_STEPS=\[\n[\s\S]*?\]\];", '''const TOUR_STEPS=[
 ['#modes','This is the galaxy. Each planet is one CHEM 3B unit. Free a planet to open the next one and unlock the next part of the story.'],
 ['#p-school','New pilot? Start at Flight School. Tap an answer to aim, then tap it again (or 🚀 Fire!) to shoot. No timer and no damage here.'],
 ['#p-1','On a planet you face 8 Scramblers. A wrong shot costs a shield. 💡 Hint is free, and 👀 Show answer is always there. Miss one and the next Scrambler is a 🔁 second chance on the same skill. Hit 3 in a row to earn a ❄️ Freeze and 6 in a row for a 🔍 Scan. The 👑 Captain takes the last two shots: one breaks its shield, and the final hit is worth double points.'],
 ['#p-daily','Come back each day for the Daily Mission: 5 Scramblers from planets you have freed. Finish it to build a streak. Questions you miss wait in Rogue Scramblers, and Scramblers return to a planet you have not visited for a week. Earn 3 stars on a planet and a 🏅 Ace Run opens here: its hardest questions, for a gold ring on the map.'],
 ['#p-boss','Free all 17 planets to battle Lord Entropy with questions from the whole course. He fights in three phases, and the last one uses the skills you miss most. After a mission you can put your initials on that planet’s 🏆 high-score table.'],
 ['#p-blitz','⚡ Blitz: 60 seconds of quick recall from the planets you have opened. One tap answers, right answers in a row build a combo, and every miss is explained at the end. Need more time? Pick 1.5× or 2× on its start screen. With the timer off in Settings it is 20 questions with no clock.'],
 ['#p-exam','Exam coming up? Tap here, pick the units on your exam (or all 17 for the final), and battle General Disorder. The report scores each unit, and the game keeps your best score to beat. No planets needed.'],
 ['#openAll','Reviewing for an exam? Open every planet and the boss right away.'],
 ['#howBtn','❓ How to play has the three steps and every rule: shields, power-ups, Captains, the Daily Mission and more.'],
 ['#setBtn','⚙️ Settings holds the switches: the ⏱ timer (turn it off for all the time you need), ♿ Support mode (larger text, timer off, and a 🔊 Read aloud button on each question), 🔊 sound effects, 🎵 music (retro, calm or off), 🎬 story scenes and the 📺 retro screen look.'],
 ['#gallery','🖼 Gallery and sound test: watch the opening again (and the ending, after you beat Lord Entropy), play the music tracks, and see the Captains you have beaten and the high scores on this device.'],
 ['#journey','Your Flight Log: rank, XP, a Hangar with the ship paint, lasers and engine flames you have unlocked, a skill report for each unit (with a 🎯 Drill it button on each skill), badges, and a Proof of practice card: this week’s tally and a code you can send to your instructor.']];''')

io.open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf8').write(s)
left = sorted(set(re.findall(r"[^\n]{0,40}(?:\b14\b|[Cc]hapter)[^\n]{0,40}", re.sub(r'/\*[\s\S]*?\*/', '', s[s.index('<body'):]))))
print('index.html written: %d KB. Lines still saying 14 or "chapter" outside comments: %d (see --left)' % (len(s) // 1024, len(left)))
if '--left' in sys.argv:
    for l in left: print('  ', l)
