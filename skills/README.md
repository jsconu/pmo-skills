# Marketplace discovery mirror

These folders mirror the canonical skills in `plugins/ondatrace-pmo-skills/skills/`. Do not edit them directly. After changing a canonical skill, run `python scripts/sync_marketplace_skills.py` and commit the resulting changes. Verify with `python scripts/sync_marketplace_skills.py --check`. Existing plugin, ZIP, website and MCP paths are unchanged.
