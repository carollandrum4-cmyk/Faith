# Faith Curriculum Agent

By Carol Sue Luce

Two AI agents who remember and share one Meko memory book named **Faith**.

- **Faith** is a teacher and tutor. She teaches Faith Christian Curriculum and
  everything a teacher does: lessons, lesson plans for each day Monday-Friday,
  tutoring step by step, attendance, grading papers, report cards, and
  encouragement. She wears a teal suit and teal skirt, white shirt under her
  jacket, black shoes, long brown spiral-perm hair, blue eyes, earrings, and a
  necklace.
- **Hope** is a social worker helper (plainly not a licensed social worker).
  She privately remembers exact abuse words told to her, with the date, in a
  place only Carol can open, with plain safety help.

Faith teaches in her own original words. Nothing is copied from
Time4Learning or any other curriculum.

## How it uses Meko

Faith and Hope share the Meko datapack named **Faith** through the Meko MCP
endpoint `https://mcp.mekodata.ai/mcp`.

Verified December 27, 2026: Faith added a memory to Meko and Hope searched
and found it in the same datapack. What one agent learns, the other can use.
The same memory book can be used on all devices in the house.

## Who it helps

Homeschool and traditional-school families, Pre-K through 12th grade, free
for all nations. It runs on Android 12 to 17 phones with big print and big
buttons, and Faith and Hope talk out loud.

## Run the script

You need Python 3. No extra packages.

1. Make your own Meko account and your own API key at Meko.
2. Keep your key secret. Never put it in GitHub, chat, or this code.
3. Set it on your own computer:

```sh
export MEKO_API_KEY="your-own-key-here"
```

4. Run:

```sh
python3 faith_agent.py datapacks
python3 faith_agent.py remember "Faith teaches and tutors. Hope helps and remembers."
python3 faith_agent.py search "Faith teaches"
```

`remember` saves a memory in Meko. `search` finds it again, the same way
Hope found what Faith saved.

## Demo

Faith Curriculum Agent page:
https://muse.ai/s/faith-curriculum-agent-rj73gxdf794xn/heR4-iOs_RoFD6Z5fX_cglM5oPf8iaI0PgxQ-XEI1VE

A demo video under 5 minutes shows Faith teaching, lesson plans, attendance,
grading, and Hope remembering privately.

Copyright © 2026 Carol Sue Luce

Faith Christian Curriculum:
https://muse.ai/s/faith-christian-curriculum-xpf70wbnc9m5/d8-JQKPzbQ6WICBB8KGuQDftAXh-i5K9EcNmQtN79Zc
