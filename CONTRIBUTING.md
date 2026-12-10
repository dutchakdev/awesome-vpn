# Contributing to Awesome VPN

Thanks for helping keep this list useful. It is maintained by [these people](MAINTAINERS) and [everyone who contributed](https://github.com/dutchakdev/awesome-vpn/graphs/contributors).

## What Belongs Here

A project can be listed when it is:

- **Open source.** It uses an [OSI-approved license](https://opensource.org/licenses/alphabetical). Services such as leak tests and articles are fine as long as they are free to use.
- **Related to VPNs.** Servers, clients, mesh networks, protocols, libraries, circumvention tools, tunneling and reading material about them.
- **Alive.** It has commits within the last 12 months and is not archived. Finished, stable libraries can be exempted, see [Repository health](#repository-health).
- **Documented.** There is a README in English that explains what it does and how to start.
- **Useful to others.** It solves a real problem and is not a thin wrapper, a personal config or a project created last week.

Commercial products are only listed when their client or server code is published under an open-source license.

## Adding an Entry

1. Pick the right section. Use the [Where to Start](README.md#where-to-start) table and section intros as a guide. If nothing fits, propose a new section in an issue first. A new section needs at least three entries.
2. Keep entries **in alphabetical order** inside their section (case-insensitive).
3. Use this format:

   ```markdown
   - [Project Name](https://link-to-project) - Short description ending with a period.
   ```

   - Link to the source repository, not a marketing page. For mirrors, link to the mirror people actually browse.
   - The description says what the project *does*, in one line, without the project name, hype or emoji.
   - Avoid duplicates: every URL should appear only once in the list.
4. Add **one entry per pull request** and explain in the pull request why it is worth listing.
5. Run the checks below before opening the pull request.

## Removing or Updating an Entry

Open a pull request that removes the line and say why: archived, no commits for over a year, license change, moved repository, or a better alternative exists. Renamed or moved repositories should be updated to the new URL.

## Local Checks

```bash
# Markdown style
npx markdownlint-cli2 "*.md"

# Broken links (https://lychee.cli.rs)
lychee --config lychee.toml README.md

# Archived, missing, renamed or stale repositories
GITHUB_TOKEN=$(gh auth token) python3 scripts/check-repos.py
```

The same checks run in CI on every pull request.

## Repository Health

A weekly workflow (`.github/workflows/links.yml`) runs lychee and `scripts/check-repos.py` over the whole list. Problems are collected into a single open issue labeled `health-report`.

```mermaid
flowchart LR
    S[Monday cron] --> L[lychee: dead links]
    S --> R[check-repos.py: archived, missing, renamed, stale]
    L --> I{Problems?}
    R --> I
    I -->|yes| H[Open or update the health-report issue]
    I -->|no| D[Done]
```

`check-repos.py` treats a repository as stale after 365 days without commits to its default branch, or to the branch named in a `/tree/<branch>` link. Projects that are complete and still the best choice can be added to `scripts/check-repos.ignore` with a short reason.

## Review

Every pull request needs approval from at least one [maintainer](MAINTAINERS). Anyone can review and leave an LGTM. Decisions are made in the open, in the pull request or issue.

## Badge

Once your project is listed, you can add a badge to its README:

```markdown
[![Mentioned in Awesome VPN](https://awesome.re/mentioned-badge.svg)](https://github.com/dutchakdev/awesome-vpn)
```

## Code of Conduct

By participating you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
