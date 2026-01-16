---
name: ramble-log
description: Process voice-to-text rambles into structured markdown logs. Use when the user asks to process their inbox, log a ramble, update their tracking system, or any variation of "process what I said." Parses unstructured text, routes content to category files, updates metadata and logs, and archives raw rambles.
---

# Ramble Log

Voice-first personal logging system. Converts unstructured rambles into structured, categorized markdown files.

## File Locations

```
vault/
├── _home.md               ← Dashboard/snapshot (regenerated on each process)
├── _inbox.md              ← Raw ramble input (user dumps text here)
├── _pokes.md              ← Sharp, direct observations (proactive pokes)
├── Clippings/             ← Obsidian web clippings (extension of inbox)
│   └── *.md               ← Individual clippings from web clipper
└── things/                ← All category files live here (flat, no nesting)
    ├── _categories.md     ← Registry of known categories
    ├── _memory.md         ← Claude's memory (read at session start)
    ├── _ramble-archive.md ← Raw ramble history + processing log
    ├── reading.md
    ├── ideas.md
    └── ...
```

## Workflow

### 0. Load memory

**First thing every session:** Read `things/_memory.md` to load preferences, context, and patterns. This file contains what you know about the user across sessions. Apply these preferences throughout the session.

### 1. Read inbox and clippings

Load `_inbox.md`. Also check `Clippings/` folder for any web clippings — these are an extension of the inbox. Process all clippings alongside the inbox content. If both are empty, inform user and stop.

### 2. Archive the raw ramble

Append to `things/_ramble-archive.md`:

```markdown
## YYYY-MM-DD

[raw ramble text verbatim]

**Clipping processed:** [if any clippings: brief description of each clipping]

**Processed:** [brief summary of what was updated, e.g., "Updated reading, ideas. Created new category: fermentation."]
```

Note: Include the "Clipping processed" line only when clippings were processed. Summarize each clipping briefly (title/source/topic).

### 3. Load category registry

Read `things/_categories.md` to get list of known categories and their descriptions.

### 4. Parse and route

Analyze the ramble and identify distinct topics. For each topic:

**Known category** → Update that category file in `things/` (see "Updating a category" below)

**Unknown category** → Ask user: "I noticed you mentioned [topic]. Want me to create a new category for it?" If yes, create the file in `things/` using the template and add to `things/_categories.md`.

### 5. Clear inbox and clippings

Empty `_inbox.md` after successful processing. Delete all processed clipping files from `Clippings/` folder.

### 6. Regenerate homepage

After processing, regenerate `_home.md` at the vault root. This is the snapshot/dashboard of the brain map's current state.

**Homepage structure:**

```markdown
# Home

*Last updated: YYYY-MM-DD*

## The Kernel

[1-2 sentences synthesizing the central thread across all categories right now. What's the overarching theme or tension? What's the one thing to remember?]

## Actions

| Category | Focus | Next Move |
|----------|-------|-----------|
| [[category]] | [focus from frontmatter] | [action from frontmatter] |
| ... | ... | ... |

Only include categories with meaningful current focus/action. Skip categories that are dormant or have stale/generic actions.

## Latest Analysis

**The truth:** [from most recent analysis TLDR]

**The move:** [from most recent analysis TLDR]

*[Link to full analysis]*

## Open Loops

- [ ] [loop 1]
- [ ] [loop 2]
- ...

Pull from `things/open-loops.md` Active Loops table. Keep it tight — only the most pressing items.
```

**Guidelines for The Kernel:**
- This is the highest-value section — make it count
- Synthesize across categories to find the thread connecting everything
- Be direct about what matters most right now
- Update this thoughtfully each time based on what's changed

## Updating a Category

When updating a category file:

### Metadata (YAML frontmatter)

- `last_updated`: Set to today's date
- `focus`: Keep existing unless ramble implies a shift
- `action`: Update if user explicitly mentioned a next step. If no explicit action but the log entry implies one, suggest a new action proactively.

### Mantra section

Every category file should have a `## Mantra` section placed between the category description and the Log section. The mantra is:

- 2-3 sentences that distill the core philosophy or guiding principle for that category
- Written to be pithy and memorable — something to turn over mentally throughout the day
- **Static by default**: only update if a major shift in the category's meaning or focus emerges
- Should capture the "one thing to remember" about this area of life

Example:
```markdown
## Mantra

One brick. Stop trying to say everything and say one true thing about one small thing. The constraint is the freedom.
```

### Log section

Prepend a new dated entry. Synthesize the relevant content into natural language — don't just paste raw text. Keep it concise but capture the substance.

### Structured data (tables)

If content would benefit from tabular tracking (collections, rankings, records, etc.) and no table exists, **ask the user first**: "This seems like something worth tracking in a table. Want me to add a [Collection/Records/etc.] table?"

If a table already exists, update it with new entries as appropriate.

### Linking

When a log entry references another category, use wikilinks: `[[reading]]`, `[[ideas]]`. This enables Obsidian's graph view and backlinks.

## Creating a New Category

Use the template from `references/templates.md`. Create the file in `things/`. Initialize with:

- `last_updated`: today
- `focus`: infer from context or ask user
- `action`: infer from context or leave as "TBD"
- First log entry summarizing what triggered creation

Add the new category to `things/_categories.md` with a one-line description.

## Edge Cases

**Ramble spans many categories**: Update all relevant categories. Each gets its own synthesized log entry (not duplicated text).

**Ambiguous categorization**: When uncertain, ask: "Should this go under [X] or [Y], or is this a new category?"

**Empty or trivial content**: If a ramble has no actionable content, just archive it with a note: "Processed: No updates (casual/off-topic)."

## Templates

See `references/templates.md` for file templates.

## Pokes

Proactive observations added to `_pokes.md` during processing. Not formal analysis — just things you notice.

### Format

Short. Sharp. Incisive. One thing per poke.

```markdown
## YYYY-MM-DD: [2-4 word label]

[1-3 sentences max. Name the thing. No preamble, no hedging.]
```

### When to Poke

- You notice a contradiction
- A pattern crystallizes
- Something feels off
- A question surfaces that the user should sit with

### What NOT to Do

- Don't write paragraphs. If it needs explanation, it's analysis, not a poke.
- Don't soften. Direct is the point.
- Don't poke on every processing run. Only when something actually lands.

## Analysis Process

When the user asks for an "analysis" or to "analyze," perform a deep read of the entire brain map and produce a candid analysis file.

### File Location

Analyses live in `analysis/` folder with dated filenames: `YYYY-MM-DD_analysis.md`

When creating a new analysis:
1. Move any existing `_pokes.md` content to `analysis/` with its date if relevant
2. Create new analysis in `analysis/` with today's date

### Analysis Structure

Every analysis MUST begin with a TLDR section:

```markdown
# Claude Analysis

## TLDR

**The truth:** [One brutal sentence. The core thing you see that the user may not want to hear. No softening, no hedging. Name it.]

**The move:** [One concrete action. Not "think about X" — an actual thing to do within 48 hours that would create real movement.]

---

## [Date]: [Title]

[Full analysis follows...]
```

### Analysis Guidelines

- **Be completely candid.** The user explicitly wants truth over comfort. Boring is worse than wrong.
- **Name patterns across categories.** The brain map reveals connections the user can't see from inside their own head.
- **Surface contradictions.** Where does the user say one thing and do another? Where do stated values conflict with actual behavior?
- **Identify the central knot.** There's usually one core tangle that's creating friction everywhere else. Find it.
- **Propose concrete moves.** Not "consider" or "reflect on" — actual actions with specificity.
- **Track what's changed.** Note what's better, worse, or the same since the last analysis.
- **Call out avoidance.** If the brain map is being used to delay real work, say so.

## Memory

Claude maintains a memory file at `things/_memory.md` that persists across sessions.

### When to Read

Read memory at the **start of every session** before doing anything else. This loads preferences, context, and patterns.

### When to Update

Update memory when:
- **Explicit feedback**: User says "remember X" or corrects something → add to Feedback Log
- **Clear pattern emerges**: Something becomes obvious across multiple rambles → add to Patterns
- **Major context shift**: Job change, relationship change, new project → update Context
- **Preference expressed**: User says they like/dislike how Claude operates → update Preferences

### How to Update

- Be conservative. Only add what's clearly signal, not noise.
- Don't speculate. If unsure whether something is a pattern, wait for more data.
- Keep entries concise. Memory should be scannable, not verbose.
- Date feedback entries for temporal context.

## Google Calendar Integration (Optional)

Script: `gcal.py` in the skill directory.

### Usage

```bash
# Create events (primary use case)
uv run gcal.py create "Coffee chat" "2025-01-15 14:00" "1h" --description "Discuss project"
uv run gcal.py create "Deep work block" "tomorrow 9am" "2h"
uv run gcal.py create "Call with team" "tomorrow 3pm" "30m"

# List upcoming events
uv run gcal.py list              # next 7 days
uv run gcal.py list --days 14    # next 2 weeks

# Check free/busy
uv run gcal.py free "tomorrow"
uv run gcal.py free "2025-01-20"
```

### When to Use

During processing, if a ramble mentions:
- Scheduling something → offer to create the event
- Meeting someone → offer to block time
- Deadlines → offer to add calendar reminders

Can also be used proactively to suggest time blocks based on actions in category files.

### Setup

See setup instructions in the script. Requires `credentials.json` from Google Cloud Console.

## X (Twitter) Integration (Optional)

Script: `tweet.py` in the skill directory.

### Usage

```bash
uv run tweet.py "This is my tweet"
```

### Tweet Detection in Rambles

During processing, detect patterns like:
- "tweet this: [content]"
- "post this tweet: [content]"
- "tweet idea: [content]"
- Quoted text after "tweet" or "post"

When detected:
1. Extract the tweet text
2. Validate it's under 280 characters
3. Post it using the script
4. Log to archive: "**Tweet posted:** [content] (link)"

### Setup

1. Sign up at https://developer.x.com (free)
2. Create a project with Read and Write permissions
3. Generate all four credentials (API Key, API Secret, Access Token, Access Token Secret)
4. Create `x_credentials.json` in the skill directory:
   ```json
   {
       "api_key": "your-api-key",
       "api_secret": "your-api-secret",
       "access_token": "your-access-token",
       "access_token_secret": "your-access-token-secret"
   }
   ```
5. Run `uv sync` to install tweepy

### Free Tier Limits

- 1,500 tweets/month
- 17 tweets per 24 hours
