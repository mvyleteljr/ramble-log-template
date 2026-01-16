# Ramble Log

Voice-first personal logging with AI. Dump unstructured thoughts, let Claude organize them.

## What This Is

A personal knowledge system built for how humans actually think — in rambles, tangents, and half-formed thoughts. Instead of forcing yourself into structured capture, you dump everything into an inbox and say "process." Claude routes content to categorized files, maintains memory across sessions, and surfaces patterns you can't see from inside your own head.

**The philosophy:**
- Async dumps > back-and-forth conversation
- Process > capture (raw text is archived, insights are synthesized)
- Memory > repetition (Claude learns your preferences and context)
- Pokes > prompts (Claude notices things proactively)

## Quick Start

1. **Clone this repo** (or use as GitHub template)
   ```bash
   git clone https://github.com/yourusername/ramble-log.git
   cd ramble-log
   ```

2. **Install the skill**

   Copy the skill to Claude Code's global skills directory:
   ```bash
   cp -r .claude/skills/ramble-log ~/.claude/skills/
   ```

3. **Open in Claude Code**
   ```bash
   claude
   ```

4. **Add something to your inbox**

   Edit `_inbox.md` with any text — voice transcription, random thoughts, whatever:
   ```
   thinking about starting to read more, maybe that deep work book everyone talks about.
   also need to remember to follow up with sarah about the project.
   had an idea for an essay about how tools shape thinking.
   ```

5. **Process it**

   Just say: `process`

   Claude will:
   - Route content to appropriate category files
   - Archive the raw ramble
   - Clear the inbox
   - Regenerate your dashboard

## How It Works

### File Structure

```
ramble-log/
├── _home.md              ← Dashboard (auto-regenerated)
├── _inbox.md             ← Raw input (paste rambles here)
├── _pokes.md             ← Claude's observations
├── Clippings/            ← Web clippings (Obsidian extension)
├── analysis/             ← Deep analysis files
└── things/               ← All categories
    ├── _categories.md    ← Registry
    ├── _memory.md        ← Claude's memory
    ├── _ramble-archive.md
    └── reading.md        ← Example category
```

### Categories

Categories are just markdown files in `things/`. Each has:
- **Frontmatter**: `last_updated`, `focus`, `action`
- **Mantra**: Core philosophy for that life area
- **Log**: Dated entries, synthesized from rambles
- **Tables** (optional): For tracking collections, habits, etc.

Start with the defaults or add your own. When Claude encounters something that doesn't fit existing categories, it'll ask if you want to create a new one.

### Memory

`things/_memory.md` persists across sessions. Claude reads it at the start of every conversation to load:
- **Preferences**: How you like things processed, tone, etc.
- **Feedback Log**: Corrections you've given
- **Patterns**: Things Claude notices about how you think
- **Context**: Key facts about your life

Update it by giving explicit feedback: "Remember that I prefer X" or "Add this to memory."

### Pokes

When Claude notices something — a contradiction, a pattern, something off — it adds a poke to `_pokes.md`. These are short, sharp observations. No prompting required.

### Analysis

Say "analyze" for a deep read of your entire system. Claude produces a candid analysis with:
- **The truth**: One brutal sentence about what it sees
- **The move**: One concrete action for the next 48 hours
- Full analysis of patterns, contradictions, and suggestions

## Customization

### Add Categories

Edit `things/_categories.md` to add new categories, then create the corresponding `.md` file in `things/`. Use `things/reading.md` as a template.

### Tune Preferences

Edit `things/_memory.md` to set:
- Tone preferences (candid vs. gentle, etc.)
- Processing rules (ask before creating categories vs. just do it)
- Context about your life that persists

### Obsidian Integration

This vault works great with [Obsidian](https://obsidian.md):
- `[[wikilinks]]` connect categories
- Graph view shows relationships
- Web Clipper extension drops clippings into `Clippings/` folder

## Optional Integrations

### Google Calendar

Create calendar events from rambles.

**Setup:**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a project and enable Google Calendar API
3. Create OAuth credentials (Desktop app)
4. Download `credentials.json` to `~/.claude/skills/ramble-log/`
5. Run any `gcal.py` command — it'll open browser for auth

**Usage:**
```bash
cd ~/.claude/skills/ramble-log
uv run gcal.py create "Meeting" "tomorrow 2pm" "1h"
uv run gcal.py list --days 7
uv run gcal.py free "tomorrow"
```

Or just mention scheduling in your rambles and Claude will offer to create events.

### X (Twitter)

Post tweets directly from rambles.

**Setup:**
1. Sign up at [developer.x.com](https://developer.x.com)
2. Create a project with Read/Write permissions
3. Generate all four credentials
4. Create `~/.claude/skills/ramble-log/x_credentials.json`:
   ```json
   {
       "api_key": "...",
       "api_secret": "...",
       "access_token": "...",
       "access_token_secret": "..."
   }
   ```
5. Run `uv sync` in `~/.claude/skills/ramble-log/` to install tweepy

**Usage:**
Include `tweet this: "your tweet"` in a ramble, or run directly:
```bash
cd ~/.claude/skills/ramble-log
uv run tweet.py "Your tweet here"
```

## Tips

- **Voice input**: This system shines with voice transcription. Use iOS dictation, Whisper, or any speech-to-text and paste into inbox.
- **Don't overthink categories**: Start with a few, let them emerge organically.
- **Read your memory**: Periodically review `things/_memory.md` to see what Claude has learned.
- **Request analysis**: When you feel stuck, say "analyze" for an outside perspective.

## Requirements

- [Claude Code](https://github.com/anthropics/claude-code) CLI
- [uv](https://github.com/astral-sh/uv) (for optional Python integrations)
- Optional: [Obsidian](https://obsidian.md) for enhanced navigation

## License

MIT — do whatever you want with it.
