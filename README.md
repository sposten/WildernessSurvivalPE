# WildernessSurvivalPE — The "Pro Enough" Guide to Wilderness Survival

Realistic, calm, practical wilderness survival for students, young adults and families: not TV survival, but how to stay found, get through an unplanned night out, and get found fast.

## Files in This Repository

- **[`pro-enough-wilderness-survival-guide.md`](pro-enough-wilderness-survival-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, and exercises).
- **[`pro-enough-wilderness-survival-guide.html`](pro-enough-wilderness-survival-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-wilderness-survival-guide.pdf`](pro-enough-wilderness-survival-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that generates them.

## What's Inside

1. **Part 1: Why People Get Into Trouble** — Real vs. TV survival (with a 90-second history), how people actually get lost or hurt, the trip plan and call-for-help time, the Ten Essentials as systems, staying-found habits, and your phone as both best tool and single point of failure.
2. **Part 2: The Survival Mindset and Priorities** — Panic and denial, the STOP routine, an honest take on the rule of threes, the stay-put vs. self-rescue decision, heat-loss physics, and clothing as a layering system.
3. **Part 3: The Core Skills** — Emergency shelters (bivvies, space blankets, terrain, debris huts, snow cautions), fire methods that work, firecraft and fire bans, water finding and treatment with CDC numbers, why food is low priority, signaling, and PLBs, satellite messengers and phone satellite SOS.
4. **Part 4: A Day Hike Goes Sideways** — One running scenario, hour by hour: a late start, a wrong turn and a twisted ankle near dusk, shelter, fire, water, a cold night, the search, a next-morning rescue, and an honest debrief.
5. **Part 5: Weather, Environments and Hazards** — Weather and lightning, desert and heat, cold and snow, forests and mountains, water crossings and cold-water immersion (1-10-1), wildlife at a sane level, and injuries when help is hours away.
6. **Part 6: Being Found, Kids, and When the Plan Fails** — How search and rescue works, teaching kids to stay found (Hug-a-Tree), and a "when the plan fails" troubleshooting table.
7. **Appendix A:** A printable cheat sheet: trip prep, the Ten Essentials checklist, STOP, numbers worth memorizing, signals, and myths to avoid.
8. **Appendix B:** A–Z glossary.
9. **Appendix C:** Where to learn more: books, official guidance, courses and organizations, and sibling guides.

> **Not a substitute for training.** Take a hands-on Wilderness First Aid or outdoor skills course, practice the skills, and follow local rules. In an emergency, call 911 (or your local emergency number).

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-wilderness-survival-guide.md
```

To regenerate the figures: `python3 figures/make_figures.py` (plain Python, no dependencies).

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-wilderness-survival-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
