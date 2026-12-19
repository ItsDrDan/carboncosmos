# CHEM Blast-Off: Carbon Cosmos!

Space-shooter review for all of **CHEM 3B**. It is the sister game of [Mole-ky Way!](https://itsdrdan.github.io/molekyway/) (CHEM 3A) and runs on the same engine.

- 17 planets, one per CHEM 3B unit on the Study Hub (unit 1, functional groups, to unit 17, amino acid metabolism).
- Questions come from the shared question bank (`questionbank/qb.js`, tags `3B-1` to `3B-17`). The boss and Flight School use the Final Boss 3B bank (`final-exam-3b`).
- Same ship (the S.S. Avogadro) and Mission Control, but its own villains: Madame Isomer (a shapeshifter: same atoms, wrong connections), her look-alike Isomites, and Major Misfold in exam battles. Story scenes, portraits and map tiles use painted art; in battles the game draws the characters itself so they can move.

## This page is built, not edited

`index.html` is made by a script from `../molekyway/index.html`:

```bash
python3 tools/port-from-molekyway.py
~/.local/node/bin/node tools/build-snapshot.js
~/.local/node/bin/node tools/check.js
```

- **Change this game's own text** (planet names, Captains, story, tour, reference panel) in `tools/port-from-molekyway.py`, then run the three commands.
- **Change the engine** in Mole-ky Way!, then run the three commands here to carry the fix over. The port stops and names the line if a replacement no longer matches.
- `tools/build-snapshot.js` writes the offline questions (5 per unit) and the first lesson video of each unit into the page.

## What is different from Mole-ky Way!

| Piece | Here |
|---|---|
| Planets | 17, labelled "Unit" |
| 🔢 New numbers templates and the chemistry-as-action waves | None yet (`GEN` is empty) |
| Exam maps | Four exams: Exam 1 = Units 1–4, Exam 2 = 5–8, Exam 3 = 9–12, Exam 4 = 13–17, one scored section per unit (`EXSETS` in the port script). Set from the topics of the Fall 2025 exams; no exam questions are in the game |
| Class board | Off. It makes no network request. Mole-ky Way!'s board lives in the Class Game's Firebase project, and this game needs its own approved place first |
| Villains | Madame Isomer, the Isomites and Major Misfold (the cast section of the port script). Painted portraits, poses and tiles are in `assets/` under the engine's key names (entropy = Madame Isomer, scrambler = an Isomite, disorder = Major Misfold) |
| Planet and story pictures | All 17 planets, 17 unit story pictures and the ending are painted, plus this game's own backdrops, logo and share picture. See `ART-BRIEF.md` |
| Figure drawing (`fbx.js`, `fbx.css`) | Copies of `textbook/js/fbx.js` and `textbook/css/widget-base.css` (the CHEM 3B textbook's version, which draws skeletal structures) |

## Test links

`?cine=0` skips the story scenes. `?planet=6` starts that unit's mission. `?boss=1`, `?school=1`, `?exam=1-8`.

## Version history

- **1.3.1** (2026-12-15): the ending now shows all 17 planets (two rows of 9 and 8). Before, planets 15 to 17 were drawn on top of planets 8 to 10. Found in the iPhone test of the boss fight and ending.
- **1.3.2** (2026-12-15): the high-score boards start with this game's own cast (ISO, MIS, MIT in place of the Mole-ky Way! villains' initials). A scene picked in the Flight Log while the title screen is still up now plays (before, the tap did nothing until you pressed Continue).
- **1.4** (2026-12-15): **new series name.** The game is now **CHEM Blast-Off: Carbon Cosmos!** (its CHEM 3A sister is CHEM Blast-Off: Mole-ky Way!). The series name shows on the title screen, in the page header, in the credits and on the Study Hub tile. The repo, the links and saved progress are unchanged. The Flight Log scene-button fix now comes from the shared engine (Mole-ky Way! v1.24.2).
- **1.4.1** (2026-12-15): high-score boards saved before 1.3.2 now also show ISO, MIS, MIT in place of the old filler rows ENT, DIS, SCR (a row is switched only when its name and score both match the old starting row).
- **1.4.2** (2026-12-16): the 🧮 Calculator button now shows on every mission question (from Mole-ky Way! v1.25.1).
- **1.4.3** (2026-12-16): the ↩ Map button keeps its size when it asks "Tap again to leave" (it turns gold and the words show in a small tip under it), so the second click lands on it. Before, the wider label pushed the button about 175 px to the right on most laptops, because the long unit names fill the row (from Mole-ky Way! v1.25.2).
- **1.7** (2026-12-18): Fable review fixes, from Mole-ky Way! v1.28. Exam battles do 1 damage per question, so every unit section gets asked (they ended halfway before). A question filed under two units counts for the unit being played. Desktop (1001 px and wider): the mission splits into play field + question, and the card scrolls up when 🚀 Fire! would be below the screen. Blitz misses on new-numbers questions no longer leave a Rogue Scrambler. Port leftovers: Halfway There is now 9 of 17 planets, the exam subtitle says one section per unit, the chosen exam shows as pressed. The offline snapshot no longer repeats questions filed under two units (85 different questions).
- **1.6** (2026-12-18): phone turned sideways, from Mole-ky Way! v1.27. In short landscape (height 500 px or less) a mission splits into two columns: the play field stays in view on the left while the question, choices and 🚀 Fire! sit on the right. The story screen fits the height, nothing sits under the notch (`viewport-fit=cover` + safe-area padding), heights use `dvh`, and turning the phone mid-run re-measures without losing the question, shields or score. iPads and portrait phones are unchanged.
- **1.5** (2026-12-17): no-repeat memory from Mole-ky Way! v1.26. One "recently shown" list (kept on the device, up to 3,000 questions) is shared by every mode and by later visits, so a question seen in a planet mission does not come back in Ace, Blitz, Daily or an exam battle until the unit's other questions have had a turn. Ace picks hard questions you have not seen; Blitz, Last Stand and "similar question" take the least recent first. The CHEM 3A 🔢 New numbers templates stay out (the port script drops the MWX block).
- **1.3** (2026-12-15): painted art. All 53 pictures from the art brief: cast portraits and poses, 17 planets, 18 story pictures, 3 backdrops, boss/exam/rogue tiles, logo and share picture. Major Misfold's painted pose shows in exam scenes.
- **1.2** (2026-12-15): Exam 1 to Exam 4 buttons in the Exam Prep Battle, scored unit by unit. Test links `?exam=e1` to `?exam=e4`.
- **1.1** (2026-12-15): its own cast. Madame Isomer replaces Lord Entropy, Isomites replace the Scramblers, Major Misfold replaces General Disorder. New story lines, taunts and drawings; the old villain pictures are removed.
- **1.0** (2026-12-15): first build, ported from Mole-ky Way! v1.24.1.
