# Daily Brief

A one-page morning brief that Claude writes from your own calendar, email, messages and tickets. The day is a painted landscape: meetings are flags on it, and the hours already gone fade out.

![Daily Brief on a desktop, with sample content](docs/desktop.jpg)

It runs as a [Claude artifact](https://claude.ai), so there is no server and no API key. There is also an optional iPhone widget.

## What it does

- Shows today's meetings on a timeline, with a ticket for each one: who is in it, why it matters, and the links.
- Lists up to five to-dos you can tick off, what changed since your last working day, and one suggested next move.
- Reads Google Calendar, Gmail, Slack and Linear. It only reads them. If one is missing or fails, it says so and builds from the rest.
- Keeps your briefs in the artifact's own storage, which only its owner can read. Anyone else who opens the page sees a made-up sample.

## Set it up

You need a Claude account that can publish artifacts, with the apps you want connected in [Claude's connector settings](https://claude.ai/customize/connectors).

1. Clone or download this repository and open the folder in Claude Code.
2. Send Claude this:

   ```text
   Publish index.html as a new private artifact called "Daily Brief". Then declare the capabilities in capabilities.json on it, exactly as written.
   ```

3. Open the artifact, click **Build my brief**, and allow the apps when asked.

To have it ready every morning, click **Have it ready every weekday** on the page. It copies a request that you paste into a new Claude chat, which sets up a scheduled task in the cloud.

## iPhone widget (optional)

The widget uses the free [Scriptable](https://scriptable.app) app, and a scheduled task in the Claude desktop app on a Mac. The Mac has to be awake with Claude open when the task runs.

1. Install Scriptable and open it once, with iCloud Drive on and the same Apple ID as the Mac.
2. In `widget/Daily Brief.js`, paste your artifact's link into `BRIEF_PAGE`. Copy the file into the Scriptable folder in iCloud Drive.
3. In `widget/task.md`, replace `PASTE_YOUR_ARTIFACT_LINK_HERE`. In the Claude desktop app, create a local scheduled task for weekday mornings with that text as its instructions, and run it once to approve what it asks for.
4. Add a Scriptable widget to your Home Screen, edit it, and set **Script** to **Daily Brief**. To see sample content, set **Parameter** to `sample`.

| Size | Shows |
|---|---|
| Small | Your next meeting |
| Medium | Your next three meetings |
| Large | Your next three meetings and your first four to-dos |

Tap a to-do's circle to mark it done. Tap anywhere else to open the full brief. Widget ticks reach the artifact the next time the task runs.

If you use the widget's task, you do not need the page's own weekday schedule as well.

## Change it

```bash
python3 src/build.py
```

This writes `index.html` again from the files in `src/`. Edit those, not `index.html`.

| File | Holds |
|---|---|
| `src/page.js` | All the behaviour: reading apps, the writing rules, drawing |
| `src/template.html` | The design: styles, painting and fonts |
| `src/extra.css`, `src/body.html` | Styles and markup for the live page |
| `src/icons.json` | Built-in app logos. Others load when needed |
| `capabilities.json` | What the artifact may use, and who can read its storage |

To read another app, add a reader to `READ` in `src/page.js` and its tools to `capabilities.json`.

## Good to know

- Claude writes the brief, so it can miss or misjudge things. Meeting times and links come straight from your apps.
- Building a brief counts towards your Claude usage.
- The widget cannot scroll, and ticking a to-do opens Scriptable for a moment.

## License

[MIT](LICENSE). The fonts and app logos have their own terms, listed in [NOTICE.md](NOTICE.md).
