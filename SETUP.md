# Setup instructions for Claude

The person who opened this folder wants their own Daily Brief. Do the steps in order. They may not be technical: explain in plain words, and never ask them to run a command.

## 1. Create the page

1. Check that you have tools for publishing Claude artifacts. If you do not, stop and tell the person: they need to be signed in to Claude Code with a Pro, Max, Ultra, Team or Enterprise account, and on Team or Enterprise an owner may have to turn artifacts on.
2. Read `README.md` and `capabilities.json`. Then read `index.html` itself, in parts: everything that runs is above the comment "The painting and the fonts". Below it are only embedded pictures and fonts.
3. Publish `index.html`, unchanged, from this folder (`publish_files`, served as `index.html`, or your equivalent) as a new artifact with the title `Daily Brief` and the icon `calendar`. Keep it private. If they already have a Daily Brief artifact made from this project, ask whether to update that one instead.
4. Declare the capabilities in `capabilities.json` on that artifact (`declare_capabilities` or your equivalent; read how it takes them first), exactly as written: `user`, `sample`, `db` with its rules, and `mcp`. The rules make saved briefs readable only by the owner, so do not loosen them.
5. Read the declaration back and check that it matches the file.
6. Give them the link. Ask them to open it, click **Build my brief** and allow the apps. Only they can do that.

## 2. Offer the daily schedule

Once their first brief has worked, offer to have it ready every weekday. If they want it, ask them to click **Have it ready every weekday** at the top or bottom of the page and paste what it copies into this session. Confirm the time and their time zone, then create a **cloud** scheduled task with it (the `schedule` skill, or claude.ai/code/routines). Do not use a local scheduled task: that only runs while their computer is awake with Claude open. If you cannot create a cloud task, say so and tell them the page builds itself when they first open it each day. Tell them that a cloud task normally gets all of their connected apps, so they can remove any it does not need.

## 3. Offer the iPhone widget

Only if they have a Mac and an iPhone and want it, follow the widget section of `README.md` with them. Work on a copy of the widget files, and put their artifact's link in both files yourself. Copy the script into the Scriptable folder in iCloud Drive if you can reach it. Agree a time, then create a **local** scheduled task (`create_scheduled_task`) with the text of `task.md`; local is right here, because it writes to iCloud Drive on their Mac. Do not create both the cloud schedule and the widget's task: the widget's task already fills the page.

## Always

- Do not share the artifact or change who can see it.
- Do not copy a real brief into this folder.
- Finish by saying what is set up, what is not, and what they still need to click.
