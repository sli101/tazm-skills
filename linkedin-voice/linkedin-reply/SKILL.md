---
name: linkedin-reply
description: Writes LinkedIn comments, replies to people under the owner's posts, and DMs (first message to a recruiter, a hiring manager or a potential client) in the owner's own voice from ~/.linkedin-voice/voice.md. Gives 2 short options, checks them with check_post.py, and never sends anything. Use when the user says "reply to this comment", "رد على هالتعليق", "comment on this post", "اكتب رسالة لمدير التوظيف", "DM this recruiter", or pastes a LinkedIn comment or post and asks what to say.
---

# LinkedIn replies and messages

1. Read `~/.linkedin-voice/voice.md`. Missing? Run **linkedin-voice-setup** first.
2. Ask for what they are replying to (paste the post / comment / profile text) if it is not in the message, and what they want from it in one word: thanks, add value, disagree politely, start a conversation, ask for a call.
3. Write **2 options**, different in approach, each:
   - Comment or reply: 1–3 sentences. Adds something specific (a detail from their own work, a question), never «Great post! 👏».
   - DM: ≤ 80 words. Why them (one specific thing from their post or profile), who the owner is in one line, one clear ask. No flattery, no attachments mentioned unless asked.
4. Save both to a temp file and run `python "../linkedin-post/scripts/check_post.py" <file> --voice ~/.linkedin-voice/voice.md --kind reply` (the path is relative to this skill folder). Fix every ❌.
5. Show both, numbered. The owner picks, edits and sends it himself or herself. **Never send, never open LinkedIn.**
