# Daily Brief

A one-page morning brief that Claude writes from your own calendar, email, messages and tickets. The day is a painted landscape: meetings are flags on it, and the hours already gone fade out.

![Daily Brief on a desktop, with sample content](docs/desktop.jpg)

It runs inside Claude as an [artifact](https://support.claude.com/en/articles/17153992-create-and-use-artifacts), so there is no server and no API key. There is also an optional iPhone widget.

**Setting it up:** [what you need](#what-you-need) · [where to use it](#where-to-use-it) · [set it up](#set-it-up) · [every morning](#have-it-ready-every-morning) · [iPhone widget](#iphone-widget-optional) · [problems](#if-something-goes-wrong)

## What it does

- Shows today's meetings on a timeline, with a ticket for each one: who is in it, why it matters, and the links.
- Lists up to five to-dos you can tick off, what changed since your last working day, and one suggested next move.
- Reads Google Calendar, Gmail, Slack and Linear. It only reads them. If one is missing or fails, it says so and builds from the rest.
- Keeps your briefs in the artifact's own storage, which only its owner can read. Anyone else who opens the page sees a made-up sample.

## What you need

- **A paid Claude plan:** Pro, Max, Ultra, Team or Enterprise. The Free plan does not include artifacts that use your apps and save data.
- **The Claude desktop app**, for the setup. [Download it here](https://claude.com/download).
- **At least one of these apps connected** in [Claude's connector settings](https://claude.ai/customize/connectors): Google Calendar, Gmail, Slack or Linear. Google Calendar makes the biggest difference.

## Where to use it

| | Use it for | Notes |
|---|---|---|
| **Claude Code** (the Code tab in the desktop app) | Setting it up | The tested way. It can read the downloaded folder and create the page from it |
| **Claude** (web or desktop app) | Reading and building your brief every day | The best place for it. Your brief is in your Artifacts list |
| **Claude Duet** | Opening the brief, if you already use Duet | It works with the same artifacts as Claude. Setting up from Duet is untested |
| **Claude on a phone** | A quick look | Building a brief on a phone is untested |

A normal Claude chat is not the place to set it up: it does not have the folder.

## Set it up

It takes a few clicks and one message to Claude.

1. **Download it.** On this page, click the green **Code** button, then **Download ZIP**. Unzip it. You get a folder called `daily-brief-main`.
2. **Open it in Claude.** In the Claude desktop app, open the **Code** tab and start a new session on this computer, not in the cloud. Choose the `daily-brief-main` folder, the one with `README.md` directly inside. If Claude asks whether you trust the folder, look through it first if you like, then allow it.
3. **Send this message:**

   ```text
   Set up my Daily Brief by following SETUP.md.
   ```

4. **Approve two things when asked:** creating the page in your account, and setting what the page may use (your four apps, Claude, and its own private storage). Claude then gives you the link.
5. **Open the link and click Build my brief.** Allow the apps when Claude asks. The first brief takes a minute or two.

That's it. The page is private to you.

## Have it ready every morning

Click **Have it ready every weekday** on your page, then paste what it copied into a Claude Code session. Claude sets up a scheduled task that runs in the cloud, so your computer can be off. It is set for 7:30 AM on weekdays. Tell Claude if you want another time. This task can also read meeting notes, such as Granola, if you have them connected.

If you skip this, the page builds the day's brief when you first open it, once you have built one there.

## iPhone widget (optional)

The widget uses the free [Scriptable](https://scriptable.app) app, and a scheduled task in the Claude desktop app on a Mac. The Mac has to be awake with Claude open when the task runs.

1. On your iPhone, install Scriptable and open it once. Use iCloud Drive with the same Apple ID as your Mac.
2. In your Claude Code session, send this:

   ```text
   Help me set up the iPhone widget by following SETUP.md.
   ```

   Claude puts your page's link in the widget, copies it to Scriptable, and creates the daily task on your Mac. Run that task once while you are there, so you can approve what it asks for.
3. On your iPhone, add a Scriptable widget to your Home Screen, edit it, and set **Script** to **Daily Brief**. To see sample content, set **Parameter** to `sample`.

<details>
<summary>Doing it by hand</summary>

Paste your page's link into `BRIEF_PAGE` in `widget/Daily Brief.js`, and copy that file into the Scriptable folder in iCloud Drive. Replace `PASTE_YOUR_ARTIFACT_LINK_HERE` in `widget/task.md`, and use that text as the instructions of a local scheduled task in the Claude desktop app.

</details>

| Size | Shows |
|---|---|
| Small | Your next meeting |
| Medium | Your next three meetings |
| Large | Your next three meetings and your first four to-dos |

Tap a to-do's circle to mark it done. Tap anywhere else to open the full brief. Widget ticks reach the artifact the next time the task runs.

The widget's task also fills your page, so do not set up the weekday schedule as well.

## If something goes wrong

| What you see | What to do |
|---|---|
| Claude says it cannot publish artifacts | Check that you are signed in to Claude Code with a paid plan. On Team or Enterprise, ask an owner to turn artifacts on |
| The page says "This is a sample" and has no **Build my brief** button | Open it on claude.ai or in the desktop app, signed in to the account that created it. If the button is still missing, ask Claude to check the page against `capabilities.json` |
| An app is listed as missing | Connect it, or sign in to it again, in [connector settings](https://claude.ai/customize/connectors), then click **Try again** or the refresh icon, whichever you see |
| You reached your Claude limit | Wait for it to reset, then click **Try again** or the refresh icon |
| The widget waits for the first brief | Run the widget's scheduled task once, and give iCloud a minute to sync |

Still stuck? [Open an issue](https://github.com/Astronikk/daily-brief/issues). Leave out anything private from your brief.

## Change it

```bash
python3 src/build.py
```

This writes `index.html` again from the files in `src/`. Edit those, not `index.html`, then ask Claude to update your artifact with it.

| File | Holds |
|---|---|
| `src/page.js` | All the behaviour: reading apps, the writing rules, drawing |
| `src/template.html` | The design: styles, painting and fonts |
| `src/extra.css`, `src/body.html` | Styles and markup for the live page |
| `src/icons.json` | Built-in app logos. Others load when needed |
| `SETUP.md` | The steps Claude follows to set it up |
| `capabilities.json` | What the artifact may use, and who can read its storage |

To read another app, add a reader to `READ` in `src/page.js` and its tools to `capabilities.json`.

## Good to know

- Claude writes the brief, so it can miss or misjudge things. Meeting times and links come straight from your apps.
- Building a brief counts towards your Claude usage.
- The widget cannot scroll, and ticking a to-do opens Scriptable for a moment.

## License

[MIT](LICENSE). The fonts and app logos have their own terms, listed in [NOTICE.md](NOTICE.md).
