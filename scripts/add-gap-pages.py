#!/usr/bin/env python3
"""Add the two guide pages the keyword data says expedition33.wiki is missing.

    python3 scripts/add-gap-pages.py --dry-run
    python3 scripts/add-gap-pages.py

Both pages target queries where the current top ten is small sites and the site
has no page at all (DataForSEO Yahoo SERP, 2026-11-11):

    expedition 33 missables            590/mo   可攻   best small-site rank 3
    expedition 33 missable trophies    210/mo   有机会  rank 5
    expedition 33 how to save          390/mo   可攻   best small-site rank 3

Every fact here already appears in this repo (trophy-guide.json, camp-guide.json)
or is a direct consequence of it. Nothing new is asserted.
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "src", "data", "pages")
TODAY = "2026-11-11"

PAGES_DATA = {
    "missables": {
        "title": "Expedition 33 Missables - The 5 Missable Trophies and When They Close",
        "description": (
            "Clair Obscur: Expedition 33 has five permanently missable trophies. Exactly where each one closes, "
            "what to do before you leave the Prologue, and why every other area stays open after the final boss."
        ),
        "keyword": "expedition 33 missables, expedition 33 missable trophies, clair obscur missables, expedition 33 missable items",
        "lastUpdated": TODAY,
        "facts": [
            {"label": "Missable trophies", "value": "5 of 56"},
            {"label": "Close in the Prologue", "value": "2"},
            {"label": "Close in Act 3", "value": "1"},
            {"label": "Everything else", "value": "Still open after the final boss"},
            {"label": "New Game+ needed", "value": "No"},
        ],
        "sections": [
            {
                "id": "short",
                "title": "The Short Answer",
                "content": (
                    "<p>Five of Expedition 33's 56 trophies can be lost permanently, and two of them close inside the "
                    "first hour. Everything else - areas, optional bosses, relationships, collectibles - stays open "
                    "after you beat the final boss, so you do not need a second playthrough for the platinum.</p>"
                    "<p>That distinction matters more than the list itself. Most \"missables\" guides mix permanent "
                    "losses with things you simply have not done yet, which sends players restarting a 60-hour file for "
                    "no reason. The five below are the only entries where a closed door never reopens.</p>"
                ),
            },
            {
                "id": "five",
                "title": "The Five Missable Trophies",
                "content": (
                    "<table>"
                    "<thead><tr><th>Trophy</th><th>Closes at</th><th>What to do</th><th>Recoverable</th></tr></thead>"
                    "<tbody>"
                    "<tr><td>Follow the Trail</td><td>Prologue, second section</td><td>Pick up the <strong>Old Key</strong> before confirming the dialogue that moves you on</td><td>No</td></tr>"
                    "<tr><td>A Peculiar Encounter</td><td>Prologue, first section</td><td>Defeat the optional <strong>Mime</strong> at the far end of the area, right of the stairs</td><td>No</td></tr>"
                    "<tr><td>Connoisseur</td><td>Sinister Cave</td><td>Take the optional camp interaction that hands over a <strong>Record</strong></td><td>No</td></tr>"
                    "<tr><td>Maelle</td><td>Act 3</td><td>Do Maelle's relationship interaction before the story moves past it</td><td>No</td></tr>"
                    "<tr><td>Professional</td><td>Any time</td><td>Beat a boss without taking damage - easiest on the Chromatic Lancelier once you are overlevelled</td><td>Yes, until the fight is gone</td></tr>"
                    "</tbody>"
                    "</table>"
                    "<p>Four of the five are one-time events in a place you cannot return to. The fifth is a skill check "
                    "rather than a locked door, which is why it sits at the bottom of the list.</p>"
                ),
            },
            {
                "id": "prologue",
                "title": "Prologue: The Two That Close First",
                "content": (
                    "<p>The Prologue is split into two sections, and each one holds a missable. Both close the moment "
                    "you confirm the dialogue that advances you, so the rule is simple: <strong>explore everything, then "
                    "advance</strong>.</p>"
                    "<h3>First section: the Mime</h3>"
                    "<p>There is an optional Mime at the far end of the first area, to the right of the staircase. Only "
                    "this specific Mime counts for <em>A Peculiar Encounter</em> - later Mimes do not. It usually drops "
                    "an outfit or hairstyle, which is a good sign you have found the right one.</p>"
                    "<h3>Second section: the Old Key</h3>"
                    "<p>Before you confirm any \"continue\" prompt, search the second section for the Old Key. It unlocks "
                    "the doors holding Journal entries for the rest of the game, so losing it does not just cost you one "
                    "trophy - it costs you every Journal behind a locked door, and with them <em>Follow the Trail</em>.</p>"
                ),
            },
            {
                "id": "sinister",
                "title": "Sinister Cave: The Camp Interaction",
                "content": (
                    "<p><em>Connoisseur</em> requires Record collectibles, and one of them is not in a chest. It comes "
                    "from an optional camp interaction in the Sinister Cave, which is exactly the kind of thing players "
                    "skip because the camp menu looks like a rest stop rather than a content hub.</p>"
                    "<p>Talk to everyone at camp when the story puts you in the Sinister Cave. Records can be played at "
                    "camp to change the ambient music, so once you have it you can confirm it in the collection. The "
                    "trophy may also pop early because of a known glitch with duplicated Records - if it unlocks "
                    "unexpectedly, check the list rather than assuming you missed it.</p>"
                ),
            },
            {
                "id": "maelle",
                "title": "Act 3: Maelle's Interaction",
                "content": (
                    "<p>Act 3 is the last chance for a missable. Maelle's relationship interaction has to be done before "
                    "the story moves past that point; the trophy is named after her, and missing the conversation locks "
                    "it out for the rest of the file.</p>"
                    "<p>The practical habit: after every story beat in Act 3, check camp. Relationship interactions do "
                    "not announce themselves as urgent, and this one does not look different from the optional "
                    "conversations you can safely ignore elsewhere.</p>"
                ),
            },
            {
                "id": "professional",
                "title": "Why Professional Is on the List",
                "content": (
                    "<p><em>Professional</em> asks for a boss kill with no damage taken. Nothing about progressing the "
                    "story can lock it, but bosses you have already beaten are gone, so every cleared encounter is one "
                    "fewer chance. The community approach is to skip the Chromatic Lancelier on first meeting and come "
                    "back overlevelled, which turns a hard fight into a short one.</p>"
                    "<p>If you are hunting it deliberately, treat it as a post-game task: pick a boss you outscale, use "
                    "defensive Pictos, and do not attempt it on a fight where an unblockable attack can clip you at the "
                    "last phase.</p>"
                ),
            },
            {
                "id": "not-missable",
                "title": "What Is Not Missable",
                "content": (
                    "<p>Everything below stays available permanently. After the final boss you load your save and "
                    "continue from the last Expedition Flag, with the whole map intact:</p>"
                    "<ul>"
                    "<li><strong>All areas</strong> - nothing is sealed off by story progress</li>"
                    "<li><strong>90+ optional bosses</strong>, including the hardest fights in the game</li>"
                    "<li><strong>Endless Tower</strong> completion and every relationship track that is not Maelle's Act 3 scene</li>"
                    "<li><strong>Collectibles</strong> - Journals, Records, Lost Gestrals and Tints</li>"
                    "<li><strong>Post-game levels and Pictos</strong>, so anything that was too hard can be retried stronger</li>"
                    "</ul>"
                    "<p>There is also no New Game+ requirement for any trophy. If you finished the story and only then "
                    "decided to chase the platinum, you have lost nothing except time.</p>"
                ),
            },
            {
                "id": "checklist",
                "title": "The Only Checklist You Need",
                "content": (
                    "<ol>"
                    "<li>Prologue, first section: kill the Mime before the stairs.</li>"
                    "<li>Prologue, second section: find the Old Key before confirming the advance dialogue.</li>"
                    "<li>Sinister Cave: do every camp interaction, not just the ones that look like story.</li>"
                    "<li>Act 3: check camp after each story beat until Maelle's conversation appears.</li>"
                    "<li>Any time after that: one no-damage boss kill.</li>"
                    "</ol>"
                    "<p>Five lines, and four of them happen before the end of Act 1. If you have already passed the "
                    "Prologue, the <a href=\"/trophy-guide\">trophy guide</a> covers what is still reachable and the "
                    "<a href=\"/boss-order\">boss order</a> covers the fights you can still use for the no-damage kill.</p>"
                ),
            },
        ],
    },

    "how-to-save": {
        "title": "How to Save in Expedition 33 - Autosave, Flags and Camp",
        "description": (
            "Expedition 33 has no manual save. It rotates 21 autosave slots, saves when you rest at a flag or change "
            "an outfit, and keeps everything open after the final boss - here is how not to lose progress."
        ),
        "keyword": "expedition 33 how to save, expedition 33 save, expedition 33 autosave, clair obscur how to save",
        "lastUpdated": TODAY,
        "facts": [
            {"label": "Manual save", "value": "Not available"},
            {"label": "Autosave slots", "value": "21, rotated"},
            {"label": "Force a save", "value": "Return to Title Screen, or change an outfit"},
            {"label": "Expedition Flags", "value": "Heal and respawn enemies"},
            {"label": "Camp", "value": "Does not heal, does not respawn"},
        ],
        "sections": [
            {
                "id": "no-manual",
                "title": "There Is No Manual Save",
                "content": (
                    "<p>Expedition 33 does not give you a save button, and there is no save option in the pause menu. "
                    "The game saves itself, continuously, and rotates through <strong>21 autosave slots</strong> rather "
                    "than overwriting a single file.</p>"
                    "<p>That design is the reason two things are true at once. You cannot lose hours by forgetting to "
                    "save; you also cannot rewind a decision by reloading an earlier slot at will. The 21 slots are a "
                    "safety net against corruption, not a save-scumming tool, and the game does not offer a slot picker "
                    "at load time.</p>"
                ),
            },
            {
                "id": "force",
                "title": "How to Force a Save",
                "content": (
                    "<p>Two actions explicitly trigger a save, and both are quicker than they sound:</p>"
                    "<ul>"
                    "<li><strong>Return to Title Screen</strong> - this writes the current state before dropping you out</li>"
                    "<li><strong>Changing an outfit item</strong> - any outfit swap commits the game</li>"
                    "</ul>"
                    "<p>If you are about to attempt something risky - a hard optional boss, a long dungeon, a "
                    "collectible-heavy area - do one of those first. They cost a few seconds and they pin the current "
                    "position.</p>"
                ),
            },
            {
                "id": "flags",
                "title": "Expedition Flags vs Camp",
                "content": (
                    "<p>The two rest systems do different things, and confusing them is the most common way to lose "
                    "ground:</p>"
                    "<table>"
                    "<thead><tr><th></th><th>Expedition Flag</th><th>Camp (D-Down)</th></tr></thead>"
                    "<tbody>"
                    "<tr><td>Heals the party</td><td>Yes, fully</td><td>No</td></tr>"
                    "<tr><td>Respawns enemies</td><td>Yes, all of them in the area</td><td>No</td></tr>"
                    "<tr><td>Available</td><td>Fixed locations only</td><td>Anywhere on the world map</td></tr>"
                    "<tr><td>Upgrades and relationships</td><td>No</td><td>Yes - Curator, Lumina, conversations</td></tr>"
                    "</tbody>"
                    "</table>"
                    "<p>So a flag is a checkpoint plus a respawn, and camp is a menu. If you want to heal without "
                    "bringing every enemy in the zone back, use Chroma Elixirs - they refill at every rest point and are "
                    "meant to be spent. The <a href=\"/camp-guide\">camp guide</a> covers the upgrade and relationship "
                    "side in full.</p>"
                ),
            },
            {
                "id": "point-of-no-return",
                "title": "Is There a Point of No Return?",
                "content": (
                    "<p>For content, no. After the final boss you load your save and continue from the last Expedition "
                    "Flag, with every area, optional boss and collectible still reachable. Nothing is soft-locked by "
                    "finishing the story.</p>"
                    "<p>For the five trophies listed on the <a href=\"/missables\">missables page</a>, yes - but those "
                    "close long before the ending, and each one closes at a specific story beat rather than at the final "
                    "boss.</p>"
                ),
            },
            {
                "id": "save-files",
                "title": "Where the Save Files Live",
                "content": (
                    "<p>The game does not show a save path, and the location differs by platform and storefront - a "
                    "Steam install, a Game Pass install and a PS5 profile do not store saves the same way. We do not "
                    "publish a folder path here because a wrong path is worse than none: people delete things.</p>"
                    "<p>What you can rely on instead is the in-game behaviour above - 21 rotated slots mean a corrupt "
                    "or interrupted save rarely costs more than the last few minutes.</p>"
                ),
            },
        ],
    },
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    for slug, data in PAGES_DATA.items():
        path = os.path.join(PAGES, f"{slug}.json")
        body = {"slug": slug, **data}
        words = sum(len(s["content"].split()) for s in body["sections"])
        exists = os.path.exists(path)
        print(f"{'覆盖' if exists else '新建'} {slug:<12} {words:>4}词 {len(body['sections'])} 段  {body['title'][:60]}")
        if not args.dry_run:
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(body, fh, ensure_ascii=False, indent=2)
                fh.write("\n")

    print("\n完整" if not args.dry_run else "\n(dry-run)")


if __name__ == "__main__":
    sys.exit(main())
