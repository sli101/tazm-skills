---
name: linkedin-post
description: Drafts a LinkedIn post in the owner's own voice. Reads ~/.linkedin-voice/voice.md, turns a raw idea into 3 different openings for the owner to pick, writes the full draft, then runs check_post.py to strip machine-sounding words before showing it. The owner is the editor-in-chief: nothing is ever posted by this skill. Use when the user says "write a LinkedIn post", "اكتب لي بوست لنكدإن", "عندي فكرة بوست", "سوّ بوست عن…", "post about my project", or pastes notes and asks for a post.
---

# LinkedIn post — you draft, the owner decides

## 0. Voice first

Read `~/.linkedin-voice/voice.md` (Windows: `%USERPROFILE%\.linkedin-voice\voice.md`).
- Missing or still the empty template? Stop and run the **linkedin-voice-setup** skill first. Say why in one line: «Without your voice file the post will sound like everyone else's AI post.»
- Follow every line of it: language, length, emojis, hashtags, «Never say», «Never post about».

## 1. The idea

Ask for the raw idea in one message if they did not give it: «What happened? One or two lines, messy is fine.» Good raw material: a project they finished, a problem they fixed, a mistake and what it taught them, a number that changed, something a colleague or client said.
If it touches «Never post about» (a client's name, salaries, their employer's secrets) say so and suggest how to tell it without that detail.
Ask ONE follow-up only if a key fact is missing (the number, the result). Never invent a number, a client, an award or a feeling they did not mention. Put `[number?]` where a fact is missing.

## 2. Three openings

LinkedIn shows about the first 2–3 lines before «…see more». Write 3 openings, each a different angle, each ≤ 2 short lines:
1. **The moment** — drop the reader into the scene («At 11pm the report was still wrong.»)
2. **The result / number** — lead with what changed.
3. **The honest lesson or a question** — what they would tell their younger self.
Number them. Ask: «Which one sounds like you? (or mix: 1 + the ending of 3)».

## 3. The draft

Using the chosen opening, write the post:
- Their rhythm from «How I sound» and their samples, not a generic LinkedIn template. Reuse their own words from «Words I use» where they fit naturally.
- Short paragraphs (1–3 lines). One idea per post.
- End with what they want from the reader (a question, an invite to talk) only if it fits their goal.
- Emojis and hashtags only as the voice file allows.

## 4. Check before showing

Save the draft to `~/.linkedin-voice/drafts/<YYYY-MM-DD>-<short-slug>.md`, then run:

```
python "<this skill folder>/scripts/check_post.py" "<draft file>" --voice "~/.linkedin-voice/voice.md"
```

Fix every ❌ and rerun until the result is ✅ (warnings ⚠ may stay if you can say why). If Python is not available, apply the same checks by hand from `scripts/check_post.py` (the phrase lists are at the top of the file).

## 5. Hand it over

Show: the final post (ready to copy), then one line «Checked: ✅ no machine phrases, N words, opening fits before "see more"».
Then: «You're the editor: change anything. Want it shorter, warmer, or with a question at the end?»
**Never post, schedule or open LinkedIn for them.** They copy and publish it themselves.

## Learning from edits

If the owner rewrites part of the draft, compare it with your version. If the same kind of change happens twice (they always cut your last line, always swap a word), add it to their voice file under «How I sound» or «Never say», and tell them in one line.
