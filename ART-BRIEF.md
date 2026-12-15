# Carbon Cosmos! art brief

The game works without any of these: it draws its own planets and shows the story as text. Everything else (ship, Scramblers, Lord Entropy, General Disorder, Mission Control, backdrops, mode tiles, badges) is shared with Mole-ky Way!.

**Style for every picture:** the same flat cartoon style as the Mole-ky Way! art: thick dark-navy outlines, bright flat colors, small white sparkles, deep navy space behind. No words, letters, numbers or chemical formulas in any picture. Friendly, not scary.

## A. Planet tiles (17 pictures)

Each one: a single round planet, centered, **transparent background**, 512 × 512 PNG. File names `planet-1.png` to `planet-17.png`.

| # | Planet | Unit | Main colors | What the surface shows |
|---|---|---|---|---|
| 1 | Functiona | Functional groups | green | a patchwork of small fields, each a different pattern, like labelled garden plots |
| 2 | Alkara | Alkanes, alkenes, alkynes | sand and grey | long zigzag ridges, like carbon chains seen from space |
| 3 | Benzara | Aromatic compounds | purple, with a ring | hexagon-shaped plates, like a honeycomb; one thin ring around the planet |
| 4 | Hydroxa | Alcohols, phenols, thiols, ethers | sky blue | blue springs and round water drops |
| 5 | Carbonyla | Aldehydes and ketones | orange | warm orange dunes with two tall twin peaks |
| 6 | Chiralis | Chirality | lavender, with a ring | a planet split down the middle into two mirror-image halves |
| 7 | Estera | Carboxylic acids and esters | pink and red | orchards of round fruit trees |
| 8 | Aminara | Amines and amides | deep blue | blue crystal towers |
| 9 | Saccharon | Carbohydrates | golden yellow, with a ring | sugar-cube hills and a ring that looks like a string of beads |
| 10 | Lipidia | Lipids | butter yellow | smooth, shiny, with round oil-drop bubbles |
| 11 | Peptida | Amino acids and proteins | magenta | curly ribbon mountains, like a folded ribbon |
| 12 | Enzymos | Enzymes and vitamins | teal, with a ring | puzzle-piece continents that fit together |
| 13 | Helixa | Nucleic acids | blue-green | a twisted ladder band wrapped around the planet |
| 14 | Glycolys | Carbohydrate metabolism | light orange | a river that splits in two |
| 15 | Mitochon | Metabolism and energy | red-orange, with a ring | a bean-shaped glow with folded ridges inside, and small lightning sparks |
| 16 | Ketona | Lipid metabolism | dark gold | a long chain of hills cut into pairs |
| 17 | Ureon | Amino acid metabolism | yellow-green, with a ring | a looping river that circles back on itself |

## B. Story pictures (18 pictures)

Each one: a wide scene, 1536 × 1024 PNG, no transparency. File names `story-1.png` to `story-17.png` and `story-end.png`. Each shows that planet after it is freed, with the flask-shaped rocket (the S.S. Avogadro, teal liquid inside) small in the sky.

1. Functiona: neat garden plots, each with a different plant, and little signposts with shapes (no letters).
2. Alkara: straight zigzag roads running to the horizon.
3. Benzara: a city of hexagon towers under a ringed sky.
4. Hydroxa: fountains and blue springs flowing again.
5. Carbonyla: orange dunes at sunset, twin peaks.
6. Chiralis: a hall of mirrors where a left glove and a right glove face each other.
7. Estera: a fruit orchard with baskets of pears, bananas and pineapples.
8. Aminara: blue crystal towers with a soft glow.
9. Saccharon: fields of wheat and sugar cane, a bead-string ring in the sky.
10. Lipidia: a calm golden sea with round bubbles floating up.
11. Peptida: ribbon-shaped bridges folding across a pink valley.
12. Enzymos: a workshop where puzzle pieces click together.
13. Helixa: a library with a giant twisted-ladder staircase.
14. Glycolys: a water mill on a river that splits in two.
15. Mitochon: a power station shaped like a bean, glowing, with sparks.
16. Ketona: a conveyor belt cutting a long chain into pairs.
17. Ureon: a river looping in a circle and flowing clean out to sea.
18. Ending: all 17 planets in a calm arc, the rocket in front, the purple storm cloud breaking apart far behind.

## C. Optional: its own logo and share picture

Until these exist the game uses the Mole-ky Way! logo and share picture (neither has words on it).

- `logo.png`: round badge, 512 × 512, transparent outside the circle. The flask rocket flying past a planet covered in hexagons, with a twisted-ladder (double helix) trail behind the rocket in place of the star trail.
- `share.jpg`: 1200 × 630. The flask rocket, five Scramblers, the purple storm cloud, and a row of planets that includes a hexagon planet, a ringed bead planet and a twisted-ladder planet.

## After the art arrives

Convert to WebP into `assets/` (planet tiles 256 px, story pictures 1280 px wide). Then in `tools/port-from-molekyway.py` list the planet numbers in `PLANET_ART` and the story keys in `STORY_ART`, and run the three build commands in the README.
