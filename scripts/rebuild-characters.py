#!/usr/bin/env python3
"""Rebuild /characters so the six playable characters are the substantive core.

The page carried 86 words about the playable cast and 844 words of NPC lore.
Bing's position for "expedition 33 characters" fell 5.0 -> 6.0 the week the
lore section landed, while impressions rose. Fix: put a per-character section
behind the roster table, move lore to the bottom, lead the metadata with the
roster.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "src/data/pages/characters.json")

ACCENT = 'style="color:var(--accent);text-decoration:underline;text-underline-offset:2px"'


def a(path, text):
    return f'<a href="{path}" {ACCENT}>{text}</a>'


WHAT_THEY_DO = f"""<p>Six characters, three party slots. The useful question is never "who is strongest" but "which three for this fight" &mdash; and each character answers that with a single mechanic the rest of their kit hangs on. Below is what that mechanic does, what it costs you, and when to bring them.</p>
<h3>{a('/Gustave', 'Gustave')} &mdash; Overcharge burst, Act 1 only</h3>
<p>Every skill Gustave uses charges the mechanical arm. At full charge his next release hits for a multiple of normal damage, which makes him the strongest single-target opener in the game &mdash; for exactly one act. He leaves the roster at the end of Act 1, so treat him as a tool you spend rather than a character you invest in. The order matters more than the gear: cheap multi-hit skills to charge the arm, a Mark on the target, then release. Everything that raises damage taken by the enemy multiplies the burst.</p>
<h3>{a('/Lune', 'Lune')} &mdash; elemental Stains</h3>
<p>Lune's spells leave elemental Stains on the field &mdash; Fire, Ice, Lightning and Dark &mdash; and specific abilities consume them for amplified damage. She is also the only reliable healer in the roster, which usually makes her the third slot whenever a fight needs both damage and sustain. Her weapon choice changes the ramp more than anyone else's: Trebuchim generates random Stains on Free Aim shots, turning a three-turn setup into a two-turn one. Skills and weapons in order: {a('/best-builds#lune-build', 'Lune build')}.</p>
<h3>{a('/Maelle', 'Maelle')} &mdash; three Stances</h3>
<p>Maelle switches between Defensive, Offensive and Virtuose Stance. Defensive farms AP on parry and dodge, Offensive trades defence for damage, Virtuose is maximum output with no downside attached. Switching stance grants +1 AP, so the correct play is to cycle rather than camp: reach Virtuose, spend the turn, drop out, come back. Fencer's Flurry applying Defenseless to every enemy on screen is the cleanest physical opener in the game.</p>
<h3>{a('/Sciel', 'Sciel')} &mdash; Foretell into Twilight</h3>
<p>Sciel puts Foretell stacks on enemies with her cards. Foretell raises the damage they take from every source, not just from her, so she makes the rest of the party hit harder before she does anything herself. Separately, her Sun skills build Twilight charge, and Twilight is the state where her area damage becomes the best in the roster. Sealed Fate is the skill that makes the build worth committing to &mdash; critical hits stop removing Foretell, so the debuff survives the burst window. Her weakness is timing: Twilight expires, and she needs a party that can hold the line while she ramps.</p>
<h3>{a('/Verso', 'Verso')} &mdash; Perfection Rank</h3>
<p>Verso's damage scales with Rank, D through S. Attacking, dodging and parrying raise it; taking a single hit drops it. That one rule defines his entire build &mdash; he wants long uninterrupted turns and a partner who covers defence, and he is the worst pick against bosses with unavoidable chip damage. He joins in Act 2, in the Sinister Cave, and becomes the strongest pure DPS in the game once you can hold S-Rank through a full fight.</p>
<h3>{a('/Monoco', 'Monoco')} &mdash; Bestial Wheel</h3>
<p>Monoco transforms into enemies you have already beaten and uses their moves, so his ceiling is literally the number of bosses you have killed. Rush the story and he is mediocre; clear the optional fights and he is a top-tier damage dealer. His second use is support: Potier Energy hands AP to the whole party, which makes him the enabler for expensive rotations like Sciel's Twilight setup. Late Act 2 recruit.</p>
<h3>Who to bring</h3>
<p>Through Act 1 the answer is Gustave, Lune and Maelle for almost everything &mdash; Gustave bursts, Maelle opens with Defenseless, Lune keeps the party alive. Once Verso arrives the default trio becomes Verso, Lune and Maelle: Verso holds S-Rank while Maelle cycles stances and Lune covers healing. Swap Maelle for Sciel in rooms with several enemies, and swap the third slot for Monoco any time you would rather have AP than damage.</p>"""


DESCRIPTION = (
    "All six playable characters in Expedition 33: what each one's mechanic does, "
    "when they join, and which three to bring. Plus the NPCs behind the story."
)


def words(html):
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", html)))


def main():
    d = json.load(open(PATH, encoding="utf-8"))
    sections = d["sections"]
    ids = [s["id"] for s in sections]

    # 1. insert the new section right after the roster table
    if "what-they-do" not in ids:
        idx = ids.index("playable") + 1
        sections.insert(idx, {
            "id": "what-they-do",
            "title": "What Each of the Six Actually Does",
            "content": WHAT_THEY_DO,
        })
        ids.insert(idx, "what-they-do")

    # 2. lore last: playable -> what-they-do -> key-npcs -> mounts -> story-characters
    order = ["playable", "what-they-do", "key-npcs", "mounts", "story-characters"]
    by_id = {s["id"]: s for s in sections}
    missing = [i for i in order if i not in by_id]
    assert not missing, f"missing sections: {missing}"
    extras = [s for s in sections if s["id"] not in order]
    d["sections"] = [by_id[i] for i in order] + extras

    # 3. metadata leads with the roster
    d["title"] = "Expedition 33 Characters - All 6 Playable"
    d["description"] = DESCRIPTION
    d["lastUpdated"] = "2026-12-11"

    json.dump(d, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(PATH, "a").write("\n")

    total = sum(words(s["content"]) for s in d["sections"])
    print(f"title       : {d['title']}  (+21 template = {len(d['title']) + 21})")
    print(f"description : {len(d['description'])} chars")
    print(f"sections    : {[s['id'] for s in d['sections']]}")
    print(f"new section : {words(WHAT_THEY_DO)} words")
    print(f"page total  : {total} words")


if __name__ == "__main__":
    main()
