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
r('🚀 CHEM Blast-Off • ItsDrDan', '🧬 CHEM Blast-Off • ItsDrDan')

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
r("const STORY_ART='1 2 3 4 5 6 7 8 9 10 11 12 13 14 end'.split(' ');", "const STORY_ART='1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 end'.split(' ');")
r("'Fourteen planets. Each one runs on a rule of chemistry.'", "'Seventeen worlds. Each one builds the molecules of life.'")
r("'The Scramblers mixed up the units, the atoms and the formulas. Nothing works the way it should.'", "'The Scramblers mixed up the functional groups, the sugars and the enzymes. Nothing works the way it should.'")
r("[1,4,7,10,13].forEach((c,i)=>act({k:'planet'", "[1,5,9,13,17].forEach((c,i)=>act({k:'planet'")

# ---- planet pictures: none are painted yet, so the game draws its planets and asks for no missing files.
#      When assets/planet-<n>.webp exist, list their numbers in PLANET_ART below.
r("const FB={};", "const PLANET_ART=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17];   /* planet numbers that have a painted picture assets/planet-<n>.webp */\nconst hasP=src=>!/^planet-/.test(src)||PLANET_ART.indexOf(+src.slice(7))>=0,pArt=ch=>PLANET_ART.indexOf(+ch)>=0?`<img class=\"art\" src=\"assets/planet-${ch}.webp\" alt=\"\" width=\"112\" height=\"112\" onerror=\"this.remove()\">`:'';\nconst FB={};")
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
# ---- the Mole-ky Way! v1.26 CHEM 3A templates (MWX block + the line that adds them to GEN) stay out; the no-repeat memory comes over as is
rx(r"/\* MWX-START[\s\S]*?/\* MWX-END \*/\n(?:/\*[^\n]*\n)?Object\.keys\(MWX\.T\)[^\n]*\n", "")

# ---- exam battles: no fixed Exam 1 / Exam 2 section maps for CHEM 3B yet, so the picker is the final or your own units
rx(r"const EXSETS=\{1:\{name:'Exam 1'[\s\S]*?\n(?=const exSet=)", "/* The four CHEM 3B exams: which units each one covers (from the topics of Dr. Dan's Fall 2025 exams and the Exam 4 study guide; topics only, no exam questions). One scored section per unit, in order. */\nconst EXU=(n,ct)=>[PLANETS[n-1].title+' (Unit '+n+')',(k,c)=>c===n,ct];\nconst EXSETS={1:{name:'Exam 1',chs:[1,2,3,4],label:'Units 1–4',secs:[EXU(1,3),EXU(2,4),EXU(3,3),EXU(4,4)]},2:{name:'Exam 2',chs:[5,6,7,8],label:'Units 5–8',secs:[EXU(5,4),EXU(6,3),EXU(7,4),EXU(8,3)]},3:{name:'Exam 3',chs:[9,10,11,12],label:'Units 9–12',secs:[EXU(9,4),EXU(10,3),EXU(11,4),EXU(12,3)]},4:{name:'Exam 4',chs:[13,14,15,16,17],label:'Units 13–17',secs:[EXU(13,3),EXU(14,3),EXU(15,3),EXU(16,3),EXU(17,2)]}};\n")
r("${[1,2].map(n=>`<button type=\"button\" class=\"dd-btn-quiet\" data-set=\"${n}\"", "${Object.keys(EXSETS).map(n=>`<button type=\"button\" class=\"dd-btn-quiet\" data-set=\"${n}\"")
# v1.7 (Fable review 2026-12-18): Object.keys gives "1", "2"…, but S.examSet is a number, so compare as numbers
r('aria-pressed="${S.examSet===n}">', 'aria-pressed="${S.examSet===+n}">')
r("exSet().name+' battle · the real exam’s sections, in order'", "exSet().name+' battle · one section per unit, in order'")
r("The sections and their topics come from Exam Retake Prep (retakeprepCHEM3A, EXAMS): section names and topic lists only, never exam questions.", "In this game the sections are set below: one per unit, topics only, never exam questions.")
r("['p7','🌠 Halfway There','Free 7 planets',()=>freed()>=7]", "['p7','🌠 Halfway There','Free 9 planets',()=>freed()>=9]")   # 17 planets here; the badge id stays p7 so earned badges are kept
r('<small class="exnote">Exam 1 and Exam 2 battles follow the sections of the real exam, in order, and score each section. Every exam battle includes 🎓 final-exam-level questions.</small>', '<small class="exnote">Exam 1 to Exam 4 battles go unit by unit, in order, and score each unit. Every exam battle includes 🎓 final-exam-level questions.</small>')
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

# =====================================================================================================
# THE CAST (v1.1). Carbon Cosmos! has its own villain, minions and second-in-command:
#   Madame Isomer (a shapeshifter: same atoms, wrong connections), the Isomites (look-alike minions) and
#   Major Misfold (a tangled protein ribbon, in exam battles). Until their pictures are painted the game
#   draws all three itself, so Lord Entropy's and the Scramblers' painted pictures are not used here.
# =====================================================================================================
# ---- lines that change meaning, not only a name (done before the names are swapped)
r("'Rules? Order? How dull. Scramblers… mix up everything!'", "'Same atoms, darling. I only moved a few bonds. Isomites… rearrange everything!'")
r("'The Scramblers mixed up the functional groups, the sugars and the enzymes. Nothing works the way it should.'", "'The Isomites rearranged the functional groups, the sugars and the enzymes. Every molecule looks almost right, and nothing works the way it should.'")
r("'Pilot, you still know the chemistry. Find the Scrambler carrying the right answer, then fire!'", "'Pilot, look-alikes cannot fool you. Find the Isomite carrying the right answer, then fire!'")
r("{await say('Lord Entropy',pa('entropy-mad'),'No! Every answer… in order?');await say('Lord Entropy',porBoss('entropy-lost'),'My beautiful mess!')}else await say('Lord Entropy',porBoss('entropy-lost'),'No! Every answer… in order? My beautiful mess!');",
  "{await say('Madame Isomer',pa('entropy-mad'),'No! You can tell them apart?');await say('Madame Isomer',porBoss('entropy-lost'),'My beautiful look-alikes!')}else await say('Madame Isomer',porBoss('entropy-lost'),'No! You can tell them apart? My beautiful look-alikes!');")
r("'So the little pilot made it this far. Every unit at once, then. Try to keep order now!'", "'So the little pilot made it this far. Every unit at once, then. Try to tell them apart now!'")
r("if(kind==='exam'&&pa('disorder')&&!(S.cut||{}).exam){S.cut=S.cut||{};S.cut.exam=1;save();await say('General Disorder',pa('disorder'),'Lord Entropy is busy, pilot. You answer to me. Exam questions, section by section. Do try to keep up.')}",
  "if(kind==='exam'&&!(S.cut||{}).exam){S.cut=S.cut||{};S.cut.exam=1;save();await say('Major Misfold',porMis(),'Madame Isomer is busy, pilot. You answer to me. Exam questions, unit by unit. Try not to get tangled up.')}")
r("const TAUNTS=['You will never sort these out!','Order is overrated!','Let’s see you balance this!','My Scramblers never lose!','Nothing adds up anymore!'];",
  "const TAUNTS=['You will never tell them apart!','Same formula, new shape!','Which one is the real one?','My Isomites never lose!','One formula, many faces!'];")
r("'Phase 2 · The storm grows'", "'Phase 2 · The mirrors multiply'")
r("'👑 Entropy Reversed'", "'👑 Isomer Unmasked'")
r("'Entering the Entropy Star…'", "'Entering the Hall of Mirrors…'")
r("Lord Entropy scrambled the chemistry of 17 planets. Free them all!", "Madame Isomer rearranged the molecules of 17 planets. Free them all!", 2)
r("' Scramblers unscrambled')", "' Isomites sorted out')")
r("h('No Scramblers were harmed')}${b('They were only unscrambled.')}", "h('No Isomites were harmed')}${b('They were only sorted out.')}")
r("The Scramblers had swapped every label on Functiona.", "The Isomites had swapped every label on Functiona.")
r("Lord Entropy’s storm breaks apart. Seventeen worlds shine in order again, and the Carbon Cosmos has a new guardian: you. Entropy never rests, so keep practicing.",
  "Madame Isomer’s last disguise falls away. On seventeen worlds every atom is back in its right place, and the Carbon Cosmos has a new guardian: you. Look-alikes are everywhere in chemistry, so keep practicing.")
r("battle Lord Entropy with questions from the whole course. He fights in three phases", "battle Madame Isomer with questions from the whole course. She fights in three phases")
# ---- names
r("a Scrambler", "an Isomite", None); r("A Scrambler", "An Isomite", None)
r("Scrambler", "Isomite", None)
r("Lord Entropy", "Madame Isomer", None)
r("General Disorder", "Major Misfold", None)
# ---- pictures: every character has painted art (v1.3). The file names keep the engine's key names: entropy = Madame Isomer, scrambler = an Isomite, disorder = Major Misfold.
r("const POSE_ART=['entropy','ship','scrambler'],", "const POSE_ART=['entropy','ship','scrambler','disorder'],")
r("const im=a.pose&&POSE_ART.indexOf('entropy')>=0?pimg('pose-entropy-'+a.pose):null;", "const im=a.mis&&POSE_ART.indexOf('disorder')>=0?pimg('pose-disorder'):a.pose&&POSE_ART.indexOf('entropy')>=0?pimg('pose-entropy-'+a.pose):null;")
r("if(POSE_ART.indexOf('scrambler')>=0)pimg('pose-scrambler')},0);", "if(POSE_ART.indexOf('scrambler')>=0)pimg('pose-scrambler');if(POSE_ART.indexOf('disorder')>=0)pimg('pose-disorder')},0);")
r("pimg(boss?'mode-boss':'planet-'+M.p.ch)", "pimg(boss?(M.kind==='exam'?'mode-exam':'mode-boss'):'planet-'+M.p.ch)")
r("porShip=()=>pa('control')||sprite('ps'+S.ship+S.flame,64,64,()=>{cx.fillStyle='#10204a';cx.fillRect(0,0,64,64);drawShip(32,36,14)});",
  "porShip=()=>pa('control')||sprite('ps'+S.ship+S.flame,64,64,()=>{cx.fillStyle='#10204a';cx.fillRect(0,0,64,64);drawShip(32,36,14)}),porMis=()=>pa('disorder')||sprite('pm',64,64,()=>{cx.fillStyle='#2b1c10';cx.fillRect(0,0,64,64);drawBoss({x:32,y:37,R:17,mis:1})});")
r("pose:kind==='boss'?1:0})}else if(p)", "pose:kind==='boss'?1:0,mis:kind==='exam'})}else if(p)")
r("else drawBoss({x,y,R:r,hp:a.hp})}", "else drawBoss({x,y,R:r,hp:a.hp,mis:a.mis})}")
# ---- the boss tile on the map: Madame Isomer's two-sided hexagon face
rx(r"const BOSS_SVG='<svg[^\n]*?</svg>';", lambda m: "const BOSS_SVG='" + '<svg viewBox="0 0 52 52" aria-hidden="true"><path d="M26 4L45 15v22L26 48z" fill="#d6409f"/><path d="M26 4L7 15v22l19 11z" fill="#1fb5a8"/><path d="M26 4L45 15v22L26 48 7 37V15z" fill="none" stroke="#1c1030" stroke-width="2" stroke-linejoin="round"/><path d="M26 7v38" stroke="#fff" stroke-width="1.2" stroke-dasharray="3 2.5"/><ellipse cx="17.5" cy="24" rx="5" ry="3.4" fill="#fff" stroke="#1c1030" stroke-width="1.2"/><ellipse cx="34.5" cy="24" rx="5" ry="3.4" fill="#fff" stroke="#1c1030" stroke-width="1.2"/><circle cx="17.5" cy="24" r="2.3" fill="#d6409f"/><circle cx="34.5" cy="24" r="2.3" fill="#1fb5a8"/><circle cx="17.5" cy="24" r="1"/><circle cx="34.5" cy="24" r="1"/><path d="M20 35q6 5 13-1" fill="none" stroke="#ff5d8f" stroke-width="2.4" stroke-linecap="round"/></svg>' + "';")
# ---- Isomites are look-alikes: every Isomite in a wave has the same body, and their antennae end in hexagons
r("SPECIES[(((state.q&&state.q.ch)||0)+a.i)%5]", "SPECIES[(((state.q&&state.q.ch)||0)+((M&&M.i)||0))%5]")
r("cx.fillStyle='#ffe36b';cx.beginPath();cx.arc(ex,ty*s-s*.05,s*.15,0,7);cx.fill();cx.lineWidth=s*.05;cx.stroke()});",
  "cx.fillStyle='#ffe36b';cx.beginPath();for(let q=0;q<6;q++)cx.lineTo(ex+Math.cos(q*1.0472+.5236)*s*.19,ty*s-s*.05+Math.sin(q*1.0472+.5236)*s*.19);cx.closePath();cx.fill();cx.lineWidth=s*.05;cx.stroke()});")
# ---- the boss drawing: Madame Isomer (a hexagon face in two mirror-image halves) and, in exam battles, Major Misfold (a tangled ribbon ball in a cap)
NEW_BOSS = r"""function drawBoss(o){const R=o?o.R:Math.min(G.w*.15,G.h*.2),x=o?o.x:G.w/2,y=(o?o.y:G.h*.22)+(RM?0:Math.sin(G.t*1.3)*R*.07),hpF=o?(o.hp==null?1:o.hp):Math.max(0,M.hp)/M.maxHp,t=RM?0:G.t,mis=o?!!o.mis:!!(M&&M.kind==='exam'),hit=!o&&G.bossHit>.5,look=o?0:cl((G.ship.x-.5)*3);if(!o&&G.bossDead>1.6)return;cx.save();cx.translate(x+(!o&&G.bossHit&&!RM?Math.sin(G.t*70)*5*G.bossHit:0),y);if(!o&&G.bossDead)cx.globalAlpha=Math.max(0,1-G.bossDead/1.6);cx.lineJoin='round';cx.lineCap='round';
 const ga=cx.globalAlpha,dk='#1c1030',aura=c=>{const au=cx.createRadialGradient(0,0,R*.5,0,0,R*2.3);au.addColorStop(0,hexA(c,.45));au.addColorStop(1,hexA(c,0));cx.fillStyle=au;cx.beginPath();cx.arc(0,0,R*2.3,0,7);cx.fill()},
  cracks=()=>{if(hpF>.66)return;cx.strokeStyle='rgba(255,236,170,.8)';cx.lineWidth=R*.035;const cr=[[[-.95,.1],[-.75,.3],[-.8,.5]],[[.9,-.3],[1.02,-.05],[.85,.2]],[[-.2,.6],[0,.74],[.15,.64],[.3,.78]],[[.3,-.8],[.45,-.65],[.38,-.5]],[[-.7,-.55],[-.85,-.35]]];cr.slice(0,hpF<=.33?5:2).forEach(pts=>{cx.beginPath();pts.forEach(([px,py],i)=>i?cx.lineTo(px*R,py*R):cx.moveTo(px*R,py*R));cx.stroke()})};
 if(mis){/* Major Misfold */const c1=hpF>.66?'#f2a23a':hpF>.33?'#ea7f3a':'#d9534a',c2=shade(c1,-55),c3=shade(c1,50);aura(c1);
  cx.strokeStyle=c1;cx.lineWidth=R*.15;[-1,1].forEach(k=>{cx.beginPath();cx.moveTo(k*R*.9,R*.5);cx.quadraticCurveTo(k*R*1.65,R*(.5+Math.sin(t*2+k)*.1),k*R*1.45,R*1.02);cx.stroke()});
  const g=cx.createRadialGradient(-R*.35,-R*.35,R*.1,0,0,R*1.25);g.addColorStop(0,hit?'#fff':c3);g.addColorStop(.6,c1);g.addColorStop(1,c2);cx.fillStyle=g;cx.beginPath();cx.arc(0,0,R*1.1,0,7);cx.fill();
  cx.save();cx.beginPath();cx.arc(0,0,R*1.06,0,7);cx.clip();cx.lineWidth=R*.15;[[c3,0],[shade(c1,-26),1.3],[c3,2.5],[shade(c1,-26),3.9]].forEach(([c,r0],i)=>{const a=r0+Math.sin(t*.6+i)*.12;cx.strokeStyle=c;cx.beginPath();cx.moveTo(Math.cos(a)*R*1.2,Math.sin(a)*R*1.2);cx.bezierCurveTo(Math.cos(a+1.9)*R*.3,Math.sin(a+1.9)*R*1.3,Math.cos(a+3.6)*R*1.3,Math.sin(a+3.6)*R*.2,Math.cos(a+2.6)*R*1.2,Math.sin(a+2.6)*R*1.2);cx.stroke()});cx.restore();
  cx.strokeStyle=dk;cx.lineWidth=R*.07;cx.beginPath();cx.arc(0,0,R*1.1,0,7);cx.stroke();cracks();
  /* cap */cx.strokeStyle=dk;cx.lineWidth=R*.06;cx.fillStyle='#2e5d57';cx.beginPath();cx.ellipse(0,-R*.78,R*.78,R*.5,0,Math.PI,6.2832);cx.closePath();cx.fill();cx.stroke();cx.fillStyle='#1f3f3b';cx.beginPath();cx.ellipse(0,-R*.76,R*.98,R*.13,0,0,7);cx.fill();cx.stroke();cx.fillStyle='#ffe36b';cx.beginPath();cx.arc(0,-R*1.02,R*.11,0,7);cx.fill();cx.lineWidth=R*.04;cx.stroke();
  eye(-R*.4,-R*.2,R*.27,look,false,dk);eye(R*.42,-R*.24,R*.2,look,false,dk);
  cx.strokeStyle=dk;cx.lineWidth=R*.09;cx.beginPath();cx.moveTo(-R*.75,-R*.56);cx.lineTo(-R*.2,-R*.44);cx.moveTo(R*.72,-R*.56);cx.lineTo(R*.24,-R*.46);cx.stroke();
  cx.lineWidth=R*.08;cx.beginPath();cx.moveTo(-R*.42,R*.46);cx.quadraticCurveTo(-R*.2,R*.3,0,R*.46);cx.quadraticCurveTo(R*.2,R*.62,R*.42,R*.44);cx.stroke();
  cx.restore();return}
 /* Madame Isomer (drawn a little smaller: her tiara and rings need the room) */cx.translate(0,R*.22);cx.scale(.74,.74);const cA=hpF>.66?'#1fb5a8':hpF>.33?'#2a9fd0':'#d9534a',cB=hpF>.66?'#d6409f':hpF>.33?'#a04fc4':'#8f2f3a',hex=(r,rot)=>{cx.beginPath();for(let i=0;i<6;i++){const a=i*1.0472+rot;cx.lineTo(Math.cos(a)*r,Math.sin(a)*r)}cx.closePath()};
 aura(cB);cx.lineWidth=R*.07;cx.strokeStyle=hexA(cA,.6);hex(R*1.72,t*.25);cx.stroke();cx.strokeStyle=hexA(cB,.6);hex(R*1.72,-t*.25);cx.stroke();
 cx.save();hex(R*1.22,1.5708);cx.clip();const gl=cx.createLinearGradient(-R*1.2,-R,0,R);gl.addColorStop(0,shade(cA,50));gl.addColorStop(1,cA);cx.fillStyle=hit?'#fff':gl;cx.fillRect(-R*1.3,-R*1.3,R*1.3,R*2.6);const gr=cx.createLinearGradient(0,-R,R*1.2,R);gr.addColorStop(0,cB);gr.addColorStop(1,shade(cB,-40));cx.fillStyle=hit?'#fff':gr;cx.fillRect(0,-R*1.3,R*1.3,R*2.6);cx.fillStyle='rgba(255,255,255,.2)';cx.beginPath();cx.ellipse(-R*.55,-R*.66,R*.34,R*.1,-.5,0,7);cx.fill();cx.restore();
 cx.strokeStyle=dk;cx.lineWidth=R*.07;hex(R*1.22,1.5708);cx.stroke();
 cx.strokeStyle='rgba(255,255,255,.75)';cx.lineWidth=R*.04;cx.setLineDash([R*.12,R*.1]);cx.beginPath();cx.moveTo(0,-R*1.16);cx.lineTo(0,R*1.16);cx.stroke();cx.setLineDash([]);cracks();
 /* tiara */[[-.52,-1.2,.13],[0,-1.46,.19],[.52,-1.2,.13]].forEach(([gx,gy,gs])=>{cx.save();cx.translate(gx*R,gy*R);hex(gs*R,0);cx.fillStyle='#ffe36b';cx.fill();cx.lineWidth=R*.04;cx.strokeStyle=dk;cx.stroke();cx.restore()});
 [-1,1].forEach(k=>{const ex=k*R*.5,ey=-R*.12,ew=R*.3,eh=R*.2,px=ex+look*ew*.3;cx.fillStyle='#fff';cx.beginPath();cx.ellipse(ex,ey,ew,eh,0,0,7);cx.fill();cx.strokeStyle=dk;cx.lineWidth=R*.05;cx.stroke();
  cx.fillStyle=k<0?cB:cA;cx.beginPath();cx.arc(px,ey,eh*.8,0,7);cx.fill();cx.fillStyle=dk;cx.beginPath();cx.arc(px,ey,eh*.4,0,7);cx.fill();cx.fillStyle='#fff';cx.beginPath();cx.arc(px-eh*.25,ey-eh*.25,eh*.18,0,7);cx.fill();
  cx.strokeStyle=dk;cx.lineWidth=R*.08;cx.beginPath();cx.moveTo(ex-k*ew*1.05,ey-eh*.15);cx.quadraticCurveTo(ex,ey-eh*1.55,ex+k*ew*1.3,ey-eh*.7);cx.stroke();
  cx.lineWidth=R*.06;cx.beginPath();cx.moveTo(ex-k*ew*.9,ey-eh*(hpF<=.33?1.75:2.1));cx.quadraticCurveTo(ex+k*ew*.2,ey-eh*(hpF<=.33?2.2:2.9),ex+k*ew*1.2,ey-eh*(hpF<=.33?3.1:2.3));cx.stroke()});
 cx.fillStyle='#ff5d8f';cx.strokeStyle=dk;cx.lineWidth=R*.05;cx.beginPath();cx.moveTo(-R*.32,R*.52);cx.quadraticCurveTo(0,R*(hpF<=.33?.44:.76),R*.36,R*.44);cx.quadraticCurveTo(0,R*(hpF<=.33?.54:.58),-R*.32,R*.52);cx.closePath();cx.fill();cx.stroke();
 /* look-alike atoms in orbit, in mirror-image pairs */for(let i=0;i<3;i++){const a=t*.8+i*2.0944,front=Math.sin(a)>0;[1,-1].forEach(k=>{cx.globalAlpha=ga*(front?1:.4);cx.fillStyle=['#ffe36b','#8ff5e2','#ff9c8f'][i];cx.beginPath();cx.arc(k*Math.cos(a)*R*1.95,Math.sin(a)*R*.45+R*.1,R*(front?.085:.06),0,7);cx.fill()})}
 cx.restore()}"""
rx(r"function drawBoss\(o\)\{[\s\S]*?\n cx\.restore\(\)\}", lambda m: NEW_BOSS)

# The ending brings every planet back. The engine lays out 14 planets as two rows of 7; with 17,
# planets 15 to 17 landed on top of planets 8 to 10 (found on the iPhone, v1.3). Two rows of 9 and 8.
r("PLANETS.forEach((p,i)=>{const j=i%7;act({k:'planet',ch:p.ch,x:.1+j*.133,y:(i<7?.2:.36)-Math.sin(j/6*Math.PI)*.05,s:.05,",
  "PLANETS.forEach((p,i)=>{const j=i%9;act({k:'planet',ch:p.ch,x:(i<9?.08:.132)+j*.105,y:(i<9?.2:.36)-Math.sin(j/(i<9?8:7)*Math.PI)*.05,s:.044,")

# v1.3.2: the high-score boards start with this game's own cast (ISO = Madame Isomer, MIS = Major Misfold, MIT = an Isomite).
r("HS_SEED=[['ENT',1500],['DIS',1100],['SCR',800],", "HS_SEED=[['ISO',1500],['MIS',1100],['MIT',800],")
# (v1.3.2's scene-button fix now lives in Mole-ky Way! itself, v1.24.2, so it ports over with the engine.)

# v1.4.1: a board saved before v1.3.2 kept the old filler rows (ENT, DIS, SCR), because the filler rows are saved
# with the board the first time a score goes on it. A row is an old filler row when its name and its score both
# match the old starting row for that board; those now show (and save) as ISO, MIS, MIT.
r("const hsList=k=>((S.hs||{})[k]||HS_SEED.map(e=>[e[0],Math.round(e[1]*(HS_MUL[k]||1)/10)*10])).slice().sort((a,b)=>b[1]-a[1]).slice(0,5);",
  "const HS_OLD={ENT:['ISO',1500],DIS:['MIS',1100],SCR:['MIT',800]},hsSeedPts=(pts,k)=>Math.round(pts*(HS_MUL[k]||1)/10)*10;\nconst hsList=k=>((S.hs||{})[k]||HS_SEED.map(e=>[e[0],hsSeedPts(e[1],k)])).map(e=>{const o=HS_OLD[e[0]];return o&&!e[2]&&e[1]===hsSeedPts(o[1],k)?[o[0],e[1]]:e}).sort((a,b)=>b[1]-a[1]).slice(0,5);")

io.open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf8').write(s)
left = sorted(set(re.findall(r"[^\n]{0,40}(?:\b14\b|[Cc]hapter)[^\n]{0,40}", re.sub(r'/\*[\s\S]*?\*/', '', s[s.index('<body'):]))))
print('index.html written: %d KB. Lines still saying 14 or "chapter" outside comments: %d (see --left)' % (len(s) // 1024, len(left)))
if '--left' in sys.argv:
    for l in left: print('  ', l)
