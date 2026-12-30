# Engineering Agent Skills

Three independent skills for deciding whether to make a change, explaining the trade-offs and verifying the result. Use one at a time or carry the evidence from a proposal through implementation.

| Start with a question | Skill | What you get |
| --- | --- | --- |
| Will this change help? | [empirical-research](skills/empirical-research/SKILL.md) | A verdict, a reproducible check and the strongest objection |
| Which design should we choose? | [design-two-pager](skills/design-two-pager/SKILL.md) | Two pages covering the design direction and up to three decisions, including the cost of changing course |
| Can you implement or review this? | [repo-engineering-workflow](skills/repo-engineering-workflow/SKILL.md) | A scoped change with verification results, or a read-only review with actionable findings |

The design brief defaults to Chinese. Ask for English or another language in your prompt. The skills use existing repository rules, tests and decision records. They work independently and require no new project documents.

## Install

Use Git, Bash and Python 3.9+ on macOS or Linux. The installer uses the Python standard library. Preview the changes, then install into `~/.agents/skills/`.

```bash
git clone https://github.com/Leozwu/engineering-agent-skills.git
cd engineering-agent-skills
bash scripts/install.sh --dry-run
bash scripts/install.sh
```

If a skill already differs, the default installation stops before writing anything. Choose one of the following options.

**Keep your other skills and install just the research skill**

```bash
bash scripts/install.sh empirical-research
```

**Upgrade existing copies with backups**

```bash
bash scripts/install.sh --dry-run --backup
bash scripts/install.sh --backup
```

The installer skips identical directories. With `--backup`, it moves each differing directory in full to a new sibling of the skills directory, prints the location and installs a fresh copy. Local edits stay in the backup. To restore them, move the new skill aside and move its original directory back. The installer refuses to replace a skill directory that is a symlink or a regular file.

**Use another destination**

```bash
# One project
bash scripts/install.sh --dest /path/to/project/.agents/skills

# Claude Code
bash scripts/install.sh --dest "$HOME/.claude/skills"
```

For a manual installation, copy the desired directory under [skills](skills/) into your agent's skills directory. Each includes a `SKILL.md` and optional interface metadata.

## Try it

Ask your agent by name. In Codex, try these prompts individually.

> Use $empirical-research to check whether we can safely deduplicate product IDs by ignoring case. Compare with the current export contract and try to break the proposal.

> Use $design-two-pager to compare rejecting malformed IDs with preserving the original input. Write in English and show which decision would be expensive to reverse.

> Use $repo-engineering-workflow to add regression coverage for the approved ID rules. Preserve unrelated work and report what you ran.

For a routine fix, go straight to implementation. A research recommendation grants no permission to deploy or change policy.

## Learn and verify

- [Run the product ID example](examples/product-ids.md) to see how a five-row fixture can rule out a change.
- [Choose a workflow](docs/workflow.md) for reviews, design discussions and implementation.
- [Read the design principles](docs/philosophy.md) and background.

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Validation checks the collection's directory names, flat metadata format, instructions and interface prompts. The tests exercise installation in disposable directories. Evaluate engineering conclusions against your own project evidence.

## Acknowledgments

Special thanks to my colleague **Mephsito23** for inspiring both [Design Two-Pager](skills/design-two-pager/SKILL.md) and [Repository Engineering Workflow](skills/repo-engineering-workflow/SKILL.md).

The research workflow and the evidence checks in the design brief also draw on the following work.

- **[Lauren Tan (@poteto)](https://x.com/poteto)** described how agents can use design principles, project goals and empirical research together.
- **[Haobing Chu's Elemental Agent Skills](https://github.com/frankchu91/elemental-agent-skills)** showed how to connect decisions to measurable goals and preserve the evidence for future work.
- **[Dan McAteer's Empirical Research](https://www.attentionheads.ai/p/empirical-research)** and the [accompanying skill](https://github.com/DannyMac180/skills/tree/main/empirical-research) inspired the practice of testing the strongest objection and stating what would change a recommendation.

The [third-party notices](THIRD_PARTY_NOTICES.md) include both upstream MIT licenses and accompany `empirical-research` and `design-two-pager`.

## License

[MIT](LICENSE)
