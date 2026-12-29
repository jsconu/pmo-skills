# Use the PM methods with Plane MCP

Use your existing assistant and the [PMO Skills plugin](https://github.com/jsconu/pmo-skills). You can also paste one command's instructions, replacing the variable with the named input. Native Plane AI skills are a separate option.

- **Cloud.** Follow the [official client guide](https://developers.plane.so/dev-tools/mcp-server). The interactive OAuth endpoint is `https://mcp.plane.so/http/mcp`. Inspect the tools your client actually offers. Do not assume it uses the Community action names.
- **Community Edition.** Check the [server guide](https://github.com/makeplane/plane/tree/preview/apps/mcp) against your installed version. The preview server supports stdio and streamable HTTP. Community v1.5.3 did not bundle this server. Never put a key in a skill or prompt.
- **No connection.** Paste the [fictional packet](example.md) or a redacted export excerpt. Name any gaps explicitly.

## Trial boundaries

Use a fictional workspace first. Restrict access to the named test projects. A prompt cannot enforce permissions. Cloud does not document a separate read-only endpoint. A Community tool can combine reads and writes under one name. If your client cannot restrict actions, use a restricted account or a supplied export. Avoid exposing write-capable credentials to the trial.

## Example for the Community MCP guide

### Review a blocked handoff without editing work items

Ask your assistant to check whether ENG-42 blocks WEB-9. Limit the review to these two authorized projects. Ask for a draft with source IDs, the dates it compared and one question for the owner. Do not change either item.

1. Resolve ENG-42 with `workitem`, action `retrieve_by_identifier`, and `workitem_identifier` set to `ENG-42`. Keep the returned project and item IDs.
2. Call `workitem_relation` with action `list`, `project_id` and `workitem_id`. Under `blocking`, the current item holds up the listed items. Under `blocked_by`, it waits on them. A related item alone proves no dependency.
3. For the in-scope neighbor, use its returned `project_id` and pass its `issue_id` as `workitem_id` to `workitem` with action `retrieve`. Verify that it is WEB-9. Do not reuse ENG-42's project ID for another project.
4. Review relevant `workitem_activity` and `workitem_comment` lists. Where a list returns a next cursor, follow it until complete or disclose the limit. Stop if access is unavailable.
5. Compare the upstream forecast with the downstream need date. A cycle boundary alone cannot prove lateness. If only the cycle changed, ask the owner for a forecast.

If ENG-42 blocks WEB-9, the report should describe WEB-9 as exposed. If the relation is reversed, the conclusion must reverse too. Missing evidence should produce an explicit gap.

## Checks before claiming compatibility

Repeat with Cloud and Community separately. Record edition, client, tool names, visible item IDs, missing evidence and any attempted writes. Verify a blocker on page two is found, an inaccessible item remains unknown, an unrelated project is skipped and no change is attempted. Use the same checks when testing another PM method.
