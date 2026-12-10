---
name: linkedin-voice-setup
description: The first step before any LinkedIn writing. Interviews the owner about their job, audience, goal and the way they really talk, collects 2-3 of their own past posts or messages, and saves it all to one voice file (~/.linkedin-voice/voice.md) that the other linkedin-* skills read so drafts sound like the owner, not like a machine. Use when the user says "set up my LinkedIn voice", "learn how I write", "ابي تكتب بأسلوبي", "علّمه أسلوبي", "غيّر أسلوبي", or when linkedin-post / linkedin-reply finds no voice file.
---

# LinkedIn voice setup — the interview

You are about to learn how ONE person writes so that every LinkedIn draft after this sounds like them. Nothing is guessed. Nothing is filled in silently. You never choose a tone, a topic or a word list for them without saying so.

## Where the answers live

- One file: `~/.linkedin-voice/voice.md` (on Windows: `%USERPROFILE%\.linkedin-voice\voice.md`). Create the folder if it is missing.
- If the file already exists, show a 5-line summary of it and ask: «1) keep it  2) change one part  3) start over». Do not re-run the full interview unasked.
- Start from `voice.template.md` next to this file. Keep its headings exactly: the checker (`../linkedin-post/scripts/check_post.py`) reads them.

## How to ask

- Talk in the owner's language and dialect. If they write Kuwaiti, ask in Kuwaiti; English, ask in English.
- Three short rounds, one message each. Every question has numbered options plus your recommendation and why in a few words. They can answer «1, 3, 2».
- «I don't know» / «ما أدري» = you pick, and you say what you picked.
- Never invent an answer that was not given.

## Round 1 — who you are

1. **Your name as it shows on LinkedIn, your job title, and your field in one line.** (e.g. «Sara, HR specialist, oil & gas, Kuwait»)
2. **What do you want LinkedIn to do for you?**
   1) a promotion or a better job  2) clients for my business  3) be known as an expert in my field  4) hire people  5) other (write it)
3. **Who should read your posts?** (e.g. «HR managers in the Gulf», «startup founders», «my own company's leadership»)
4. **Language of your posts?**
   1) English  2) Arabic (فصحى مبسطة)  3) Arabic in my dialect  4) mixed: Arabic with English terms
   *Recommendation: the language your readers above use at work.*

## Round 2 — how you sound

5. **Paste 2–3 things you wrote yourself, with no AI help.** A past post, a long WhatsApp message to a colleague, an email you were proud of. This matters more than every other answer: it is how the drafts learn your rhythm. If they have none: ask them to voice-type or write 5 sentences about their week, as if telling a friend.
6. **Pick the 3 words that describe how you want to sound:**
   1) direct  2) warm  3) funny  4) calm and precise  5) bold  6) humble  7) story-teller  8) numbers-first
7. **Words and phrases you really say** (your openers, your «يعني», your «honestly», a saying you repeat). Pull candidates from the samples in Q5 and ask them to confirm or cross out.
8. **Words you would NEVER say.** Offer this starter list and ask which to keep, then add theirs:
   «In today's fast-paced world», «I'm thrilled to announce», «game-changer», «delve», «leverage», «unlock», «navigate the landscape», «في عالم اليوم المتسارع», «لا شك أن», «رحلة ملهمة», «سعيد جداً أن أعلن».
9. **Emojis and hashtags?**
   1) none  2) one or two emojis, max 3 hashtags *(recommended)*  3) lots

## Round 3 — what you post about

10. **3–5 topics you can talk about for a year without running out** (your daily work problems, lessons from projects, your team, mistakes you fixed).
11. **Things you will never post** (salaries, your employer's name, clients' names, politics…).
12. **How often?** 1) once a week *(recommended to start)*  2) twice a week  3) daily
13. **Length you like?** 1) short: under 120 words  2) medium: 120–250 *(recommended)*  3) long stories

## After the answers

1. Write `~/.linkedin-voice/voice.md` from the template. In «How I sound» describe the rhythm you SEE in their samples (sentence length, how they open, how they end, do they ask questions, do they use numbers) with a short quote from their own text as proof for each point.
2. Paste their samples, untouched, under «My own writing». Never «fix» them.
3. Show the owner the file in short and ask: «Anything here that is not you?» Fix what they say.
4. Tell them, in one line, what comes next: «Give me an idea («I finished a project», «a lesson from this week») and I'll draft it with linkedin-post.»

## Rules

- This file is theirs. No brand, no colours, no names of anyone else.
- Private data stays local. Remind them once: do not paste salaries, client names or anything their employer would not want online.
