# PMO Skills for Plane (preview)

Start with [Trace the Impact](skills/trace-the-impact.md) and the [fictional launch](example.md). The [command list](commands.md) covers 25 PM methods and Ask Justin. These drafts have offline checks. They still need a trial in Plane AI and against both MCP servers.

## Use Plane AI

1. In an eligible workspace with Plane AI enabled, open **Plane AI > Skills**. Create a personal skill first. Workspace admins can share a tested version later.
2. Pick a [command](commands.md). Use its name without the slash, copy the short description and paste only the contents of the code block into Instructions. Review the input variable and save.
3. In chat, type the slash command and select it. Fill its variable with an item, project or plain text as appropriate. Add any supporting excerpts, reporting dates or commitments before sending.
4. Check IDs, dates and gaps against the records. Keep the result as a draft until reviewed.

Install each desired command separately. The ZIP is a collection of instructions for copying. The catalog is an index for developers. Neither installs skills automatically. Ask Justin recommends commands and cannot install or invoke the others.

[Plane skill instructions](https://docs.plane.so/ai/ai-skills) · [Use Claude with Plane MCP](mcp.md)

## Maintain the collection

Edit the original plugin method for changes to PM judgment or the guide in `scripts/build_plane_skills.py` for Plane inputs. From the repository root run:

```sh
python scripts/build_plane_skills.py
python scripts/build_plane_skills.py --check --zip dist-plane/plane-pmo-skills.zip
python -m unittest discover -s integrations/plane/tests
```

Review the generated changes. The check fails on missing guides, extra commands, stale output, mismatched input variables or prompts longer than 8,000 UTF-16 units. Existing Claude packages are built separately. Installed copies must be updated manually.
