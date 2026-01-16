# Templates

## Category File Template

```markdown
---
last_updated: YYYY-MM-DD
focus: [one-line description of current focus/goal for this area]
action: [single concrete next step to progress this category]
---

# [Category Name]

[One line description of what this category covers.]

## Mantra

[2-3 sentences that distill the core philosophy for this category. Write to be memorable — something to turn over mentally.]

## Log

YYYY-MM-DD: [First log entry — synthesized, natural language summary of what prompted this category's creation or first update.]
```

## Category Registry Template (_categories.md)

```markdown
# Categories

| Category | Description |
|----------|-------------|
| reading | Books, articles, learning |
| ideas | Writing ideas, project concepts |
| health | Fitness, wellness, habits |
| ... | ... |
```

## Ramble Archive Entry Template

```markdown
## YYYY-MM-DD

[raw ramble text, verbatim, unedited]

**Processed:** [comma-separated list of categories updated/created]
```

## Inbox Template (_inbox.md)

```markdown
# Inbox

[Paste or dictate rambles here. They'll be processed and cleared.]
```

## Example Log Entries

Good log entries are synthesized, not raw dumps:

**Raw ramble input:**
> "so today I was reading this article about productivity and it made me think about how I structure my mornings. also had an idea for an essay about how social media changed writing. want to explore that more."

**Resulting reading.md log entry:**
> 2025-01-08: Read an article on productivity — sparked reflection on morning routines. Current structure might need rethinking.

**Resulting ideas.md log entry:**
> 2025-01-08: Essay idea: how social media changed writing. Worth developing — could explore brevity, engagement metrics, and the death of the long form.

## Example Table Structures

When tables are appropriate, use simple markdown tables. Some examples:

**Reading list:**
```markdown
## Reading

| Title | Author | Status | Rating | Notes |
|-------|--------|--------|--------|-------|
| Deep Work | Cal Newport | finished | ★★★★☆ | good on focus, less useful on execution |
| ... | ... | reading / finished / abandoned | ★★★☆☆ | ... |
```

**Ideas backlog:**
```markdown
## Ideas

| Idea | Type | Status | Notes |
|------|------|--------|-------|
| Social media & writing | essay | draft | explore brevity, engagement |
```

**Habit tracking:**
```markdown
## Habits

| Habit | Frequency | Streak | Last Done |
|-------|-----------|--------|-----------|
| Morning pages | daily | 5 | 2025-01-08 |
```

Adapt columns to what makes sense for the category. Ask user before creating.
