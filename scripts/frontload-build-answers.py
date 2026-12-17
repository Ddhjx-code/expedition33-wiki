#!/usr/bin/env python3
"""Front-load the answer on the four high-impression, low-CTR hubs.

/characters proved the pattern on 12-11: put the mechanic the query is
asking about in the first screen, push the reference wall below it, and
CTR roughly doubles (10 clicks / 280 impressions / pos 5 vs 2 / 231 / 6).
The pages below carry 885-1,301 Bing impressions a week at 0.7-2.1% CTR
because their opening section describes the character before it answers
the query. Each gets a 'Short Answer' block first: what to run, in what
order, and how to play it; the existing sections stay underneath.

Also sets lastUpdated to the real edit date so the sitemap reports it.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "src/data/pages")
DATE = "2026-12-17"

VERSO = """<p><strong>The best Verso build in Expedition 33 runs Gaulteram and treats every fight as a race to S-Rank: open with Light Holder and Assault Zero, then spend every turn at S-Rank on Phantom Stars and Follow Up &mdash; without taking a hit, because one hit drops the Rank and the damage with it.</strong></p>
<table><thead><tr><th>Choice</th><th>Run this</th><th>Why</th></tr></thead><tbody><tr><td><strong>Weapon</strong></td><td>Gaulteram</td><td>Straight personal damage with an element Verso does not cover natively. Dualiso gives a second action every turn; Sireso turns Rank into a party-wide damage buff.</td></tr><tr><td><strong>Skills, in order</strong></td><td>Light Holder &rarr; Assault Zero &rarr; Phantom Stars &rarr; Follow Up (Strike Storm with high Crit)</td><td>Light Holder is the best AP-for-Rank builder and Assault Zero is the cheap backup; Phantom Stars and Follow Up are the S-Rank payoffs, and Follow Up regularly reaches the 9,999 cap.</td></tr><tr><td><strong>Pictos</strong></td><td>Painted Power, Energising Start I&ndash;IV, Energising Parry, Full Strength, Warming Up</td><td>More AP on turn one means S-Rank sooner; Painted Power removes the damage cap once you get it.</td></tr><tr><td><strong>How to play</strong></td><td>Reach S-Rank in 2&ndash;3 turns, then never leave it. Parry everything, crit when you can.</td><td>Attacks, parries, dodges and crits build Perfection; any hit taken lowers the Rank. Luck is his most valuable attribute after Might.</td></tr></tbody></table>
<p>The rest of this page breaks down each pick in order: the <a href="#verso-overview-perfection-system">Perfection Rank system</a>, <a href="#best-skills">skills</a>, <a href="#recommended-weapons">weapons</a>, <a href="#pictos-lumina">Pictos and Luminas</a>, and <a href="#build-strategies">turn-by-turn strategies</a>.</p>"""

LUNE = """<p><strong>The best Lune build in Expedition 33 is a two-element rotation: cast a Fire skill so it leaves a Fire Stain, then consume that Stain with a Lightning skill &mdash; Immolation or Hell into Lightning Dance or Thunderfall. Stack several Stains first and unload them with Elemental Genesis for the biggest single hit.</strong></p>
<table><thead><tr><th>Choice</th><th>Run this</th><th>Why</th></tr></thead><tbody><tr><td><strong>Weapon</strong></td><td>Trebuchim early and mid, Esquim or Cleim by endgame</td><td>Trebuchim generates random Stains and enables Elemental Genesis combos; Deminerim makes Electrify cost zero AP.</td></tr><tr><td><strong>Skills, in order</strong></td><td>Immolation or Hell &rarr; Lightning Dance or Thunderfall &rarr; Elemental Trick &rarr; Elemental Genesis</td><td>Fire skills leave the Stains that Lightning consumes for extra damage and hits; Elemental Trick builds four Stains and Genesis spends them all.</td></tr><tr><td><strong>Pictos</strong></td><td>Energising Start I&ndash;IV, Energising Turn, then Critical Burn, Burn Affinity, Healing Fire</td><td>AP first &mdash; more spells means more Stains &mdash; then the Burn package, which turns Immolation into party-wide crit and healing.</td></tr><tr><td><strong>How to play</strong></td><td>Plan two moves ahead: Fire then Lightning, or Earth then Cold for extra turns and cheaper casts.</td><td>She is also the only reliable healer in the roster, so she is usually the third slot whenever a fight needs both damage and sustain.</td></tr></tbody></table>
<p>The rest of this page goes element by element: the <a href="#overview-stain-mechanic">Stain mechanic</a>, <a href="#fire-skills">Fire</a>, <a href="#cold-skills">Cold</a>, <a href="#lightning-skills">Lightning</a>, <a href="#earth-skills">Earth</a> and <a href="#multi-element-support">support skills</a>, plus <a href="#best-weapons">weapons</a>, <a href="#pictos-lumina">Pictos</a> and <a href="#build-synergies">team synergies</a>.</p>"""

MAELLE = """<p><strong>The best Maelle build in Expedition 33 gets her into Virtuose Stance on turn one &mdash; Medalum does it automatically &mdash; and keeps her there. Open with Fencer's Flurry so every enemy takes 25% more damage from the whole party, then spend Virtuose turns on Sword Ballet.</strong></p>
<table><thead><tr><th>Choice</th><th>Run this</th><th>Why</th></tr></thead><tbody><tr><td><strong>Weapon</strong></td><td>Medalum early, Jarum mid-to-late, Lithum for Mark parties</td><td>Medalum starts every fight in Virtuose; Jarum and Lithum also switch her to Virtuose on a counterattack, so parrying keeps her in her best stance.</td></tr><tr><td><strong>Skills, in order</strong></td><td>Fencer's Flurry &rarr; Sword Ballet &rarr; Pyrolyse or Phantom Strike</td><td>Fencer's Flurry applies Defenseless to all enemies; Sword Ballet is the single-target boss nuke; Pyrolyse stacks 21 Burn from Offensive Stance and Phantom Strike clears late-game groups.</td></tr><tr><td><strong>Pictos</strong></td><td>Painted Power, Energising Start I&ndash;IV, Full Strength, Augmented Counter I&ndash;III</td><td>Flat damage and more turns in Virtuose; for Burn teams add Critical Burn, Burn Affinity and Healing Fire.</td></tr><tr><td><strong>How to play</strong></td><td>Cycle stances instead of camping: every switch grants +1 AP. Parry in Defensive Stance to farm AP.</td><td>Defensive farms AP, Offensive applies debuffs, Virtuose is maximum damage with no real downside.</td></tr></tbody></table>
<p>The rest of this page covers the <a href="#maelle-overview-stance-mechanic">Stance system</a>, <a href="#best-skills">skills by stance</a>, <a href="#recommended-weapons">weapons and where to get them</a>, <a href="#pictos-lumina">Pictos and Luminas</a>, <a href="#build-synergies">team compositions</a> and <a href="#tips">advanced tips</a>.</p>"""

WALKTHROUGH = """<p><strong>This Expedition 33 walkthrough follows the main story in order: the Prologue, six Act 1 areas from Spring Meadows to Stone Wave Cliffs, six Act 2 areas from the Forgotten Battlefield to the Monolith, then Act 3 in Lumi&egrave;re &mdash; 14 primary dungeon locations connected by the overworld map, The Continent.</strong></p>
<ul><li><a href="#prologue"><strong>Prologue</strong></a> &mdash; Gustave, the Gommage, and two missables: the Old Key and the optional Mime.</li><li><a href="#act-1"><strong>Act 1</strong></a> &mdash; Spring Meadows (3&ndash;5) &rarr; Flying Waters (8) &rarr; Ancient Sanctuary (12) &rarr; Gestral Village (15) &rarr; Esquie's Nest (17) &rarr; Stone Wave Cliffs (19). Ends with Lampmaster and the White-Haired Man; unlocks swimming.</li><li><a href="#act-2"><strong>Act 2</strong></a> &mdash; Forgotten Battlefield (23) &rarr; Monoco's Station (25) &rarr; Old Lumi&egrave;re (28) &rarr; Visages (32) &rarr; Sirene (37) &rarr; The Monolith (43). Ends at the Paintress.</li><li><a href="#act-3-postgame"><strong>Act 3 &amp; postgame</strong></a> &mdash; Lumi&egrave;re and the finale; the whole map reopens for cleanup, and nothing except the flagged missables is locked out.</li></ul>
<p>Difficulty can be changed at any time without affecting trophies. Only four things in the game are permanently missable: the Old Key before leaving the second Prologue section, the Prologue Mime, one optional camp interaction in Sinister Cave, and a conversation with Maelle in Act 3 &mdash; all detailed under <a href="#missable-content">missable content</a>.</p>"""

PATCHES = [
    ("build-verso.json", "verso-build-answer", "Verso Build: The Short Answer", VERSO, "verso-overview-perfection-system"),
    ("build-lune.json", "lune-build-answer", "Lune Build: The Short Answer", LUNE, "overview-stain-mechanic"),
    ("build-maelle.json", "maelle-build-answer", "Maelle Build: The Short Answer", MAELLE, "maelle-overview-stance-mechanic"),
    ("walkthrough.json", "walkthrough-answer", "Expedition 33 Walkthrough: The Short Version", WALKTHROUGH, "overview-difficulty"),
]


def words(html):
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", html)))


def main():
    for fname, sec_id, sec_title, content, old_first in PATCHES:
        path = os.path.join(PAGES, fname)
        d = json.load(open(path, encoding="utf-8"))
        ids = [s["id"] for s in d["sections"]]
        assert old_first in ids, f"{fname}: expected first section {old_first} not found"
        if sec_id in ids:
            d["sections"] = [s for s in d["sections"] if s["id"] != sec_id]
        d["sections"].insert(0, {"id": sec_id, "title": sec_title, "content": content})
        d["lastUpdated"] = DATE
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"{fname}: +{words(content)} words ({sec_title}) -> sections[{0}]")
        print("   order:", [s["id"] for s in d["sections"]])


if __name__ == "__main__":
    main()
