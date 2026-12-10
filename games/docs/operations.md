# Games & Modding Lab — public operations guide

## Purpose and scope

This directory consolidates a recovered operational baseline (2026-12-06), game and repository manifests, and newer research directions (2026-12-09). It is an entry point, not an assertion that the listed engines, games, mods or prototypes have been implemented or run.

- `index.html`: public directory, stable IDs, evidence/activation states, projects, experiments, collaborator invitations and log.
- `style.css`: self-contained responsive theme.
- `lab.js`: progressive-enhancement search and category filters for the game and repository tables. All records are available without JavaScript.
- `docs/operations.md`: this guide.
- [Connected Scaleverse research](../../scaleverse/).
- [Research home](../../research.html).
- [Contact](../../contact.html).

## Maintaining the register

Keep stable IDs G01–G20, Q01–Q19, R01–R25 and GM-E000–GM-E004. Project IDs GM-Pxx and research IDs GM-Rxx are public directory identifiers. Do not renumber when an item is removed or a discovery reference becomes an acquisition; update its evidence, platform and notes instead. The local game/repository manifests are the original operational source; reconcile public changes with them. The website contains sanitized records only.

For each added row use existing columns and a matching `data-group` value for filtering. Add a filter option if introducing a new category. Update summary counts and the date/log when record totals or capability state change. For a new project, add a card with its ID, type, evidence state, research question and next gate. Distinguish reference, external project, tool, original design and mod research. Maintain the evidence ladder L0–L6 separately from development activation. Never infer a local test from a fork, README, acquisition report or mockup.

## Current workstreams

1. Inventory and compatibility: exact edition, host runtime, asset identity, install and launch tests.
2. Modding tools: source reading, documented supported capabilities, compatibility and reversible local tests.
3. Original development: independent mechanics, original assets, small reproducible builds.
4. Experimental research: simulations and rule variants, measured outcomes, declared invariants.
5. Documentation and community: provenance, upstream attribution, accessibility, teaching and bounded collaboration.

Priority: A Wonderful Home and No Orphans Chess. Inventory reconciliation is enabling work. Other development tracks should stay queued unless explicitly promoted.

## Experiment record template

- Run ID / project ID:
- Date / experimenter:
- Asset or original fixture / version:
- Runtime, platform, dependency versions:
- Baseline identity (private details kept separately):
- Purpose / hypothesis:
- Intervention:
- Invariants:
- Expected observation:
- Actual observation:
- Acceptance criterion / pass, fail, or blocked:
- Reproducibility notes / sanitized evidence:
- Follow-up:

A passing smoke test establishes only the scope of that test. Reproduce before making broader claims.

## Collaboration and rights

Choose a project and propose a bounded contribution: one test, small original mechanic, documented observation, compatibility check, accessibility improvement, literature map or reproducible research design. Use the existing contact page to coordinate. Follow upstream licensing and contribution rules, including Unplug's policy against AI-generated contributions. No game images, firmware, BIOS, copyrighted game assets, private saves or private local paths in the public site. Use lawful copies; publish only permitted source, original work and authorized patches. Do not test behavioral chess experiments in public ranked play or on unsuspecting players.

## Verification before publishing

Check the game and repository tables for unique IDs, valid links, evidence labels and filter groups; check navigation targets, responsive layout, keyboard focus, search behavior and no-JavaScript readability. Add a dated log entry describing actual changes, not intended achievements. Update the public directory only upon evidence and leave uncertain or blocked work identified.

## Outstanding technical work

Local asset audit; runtime compatibility; Chibi-Robo! read-only baseline; legal chess rule integration; Gauguin upstream reconnaissance; recovery of prior original project assets; Scaleverse E003 reproduction; game-agent research designs. No commercial or external game run is claimed by this website.
