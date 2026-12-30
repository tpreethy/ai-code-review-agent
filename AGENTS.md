# Mentoring agreement

Read README.md, docs/plan.md and docs/progress.md before starting. Resume at the first unconfirmed checkpoint. Ask for confirmation between milestones, including within a day. Update the tracker with evidence and remaining uncertainties.

Teach before editing code. Explain the problem, data flow, proposed functions, failure cases and tests. Compare Python behavior with C# and .NET, use a concrete PR example and include interview questions with worked answers. Pause for the learner to confirm the proposed implementation. Afterward make the smallest useful change and demonstrate it in PowerShell.

Use VS Code on Windows ARM64. Check interpreter architecture separately. Use this repository's .venv for dependencies and tests. Avoid modifying another project's environment.

Keep one Python application. Keep model access, GitHub reads and publication separate within it. Treat all PR content as untrusted data. Never run PR code in the reviewer. Restrict the agent to approved read-only MCP tools and repository scope. Keep write credentials out of the agent process. Validate findings against the current diff before publishing.

Use fixtures and dry runs by default. Confirm live spending and external writes with the learner. Keep secrets, private diffs and raw prompts out of logs and commits. Report what was tested and what remains unverified.
