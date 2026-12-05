# Short Maker

Turn a long 16:9 video into vertical 9:16 shorts for YouTube Shorts, Instagram Reels and TikTok. Everything runs on your Mac.

```bash
./start.sh
```

Then open http://127.0.0.1:8765. The server runs in the background, so your terminal is free (log: `data/server.log`). To stop it:

```bash
./stop.sh
```

`./start.sh --fg` runs it in the terminal instead (Ctrl+C stops it).

Needs: `ffmpeg` and `uv` (brew install ffmpeg). Transcription uses `mlx-whisper`, which needs an Apple Silicon Mac, plus Silero VAD. The first transcription downloads the Whisper model.

## How it works

1. **Upload** a video (mp4, mov, mkv, webm). Files a browser can't play, like HEVC or mkv, get a 720p preview copy. The final render always uses the original file.
2. **Transcribe** on your Mac with **Whisper** (pick the model in AI & settings). Whisper sometimes makes up text over silence or instrumental parts, so **Silero VAD** double-checks it: a line is removed only when Silero hears no voice there *and* Whisper itself said "no speech" or the audio is near silent. Silero alone misses singing over loud music, so it never removes text by itself. Removed lines are listed under the transcript (hover to see them). "AI: find best moments" transcribes first if needed. This gives you searchable text, word-timed captions and AI moment-picking.
3. **Make shorts** in any of these ways:
   - Press `I` / `O` (or *Start here* / *End here*) at the playhead.
   - Drag on the timeline: drag a short to move it (same length), drag its edges to change start and end. Under the preview you can also drag left/right on the **Start** / **End** boxes, scroll on them, or use ↑/↓ (hold Shift for fine or 1 s steps); click a box to type a time.
   - **Zoom the timeline** for small changes: **+ / −** under it (or the `+` `-` keys), **Zoom to short** (`Z`), **Whole video** (`0`), or pinch / ⌘-scroll on the timeline. You can zoom in until half a second fills the timeline. A ruler shows the times, scrolling sideways (or dragging the small bar under the timeline) moves along, and the view follows the playhead while playing. `,` and `.` step one frame back or forward. Start and End show hundredths of a second, and dragging those boxes gets finer as you zoom in (Alt + scroll or Alt + ↑/↓ moves them one frame).
   - **Play** (or Space) plays only the selected short and stops at its end, so you see exactly where it starts and ends (the time shows `#1 only · start–end`). To play the whole video, click the timeline outside the short first.
   - Press **+ short** on a transcript line.
   - Press **AI: find best moments**.
4. **Pick a template.** There are 14 built-in templates (solid, gradient, blurred video and patterns). In the **Template** tab you can tweak one and *Save as new template*. You can also *Upload background* to build a template from your own image, or import/export templates as `.json`.
5. **Edit on the preview with the mouse:** hover over the title, channel, links, captions or video and drag it up or down. Click it for **A− / A+** (size), **↕− / ↕+** (line spacing, for captions and title), **Edit** and **Reset**. Double-click to edit: the title right on the preview, the channel and links in Channel & links, a caption at its lyric line or transcript row. The **Edits** switch above the preview decides where moves and Template-tab changes go: **All shorts** (default) or **This short**. Positions and sizes are kept when you switch a short's template, and a new short starts with the layout of the one you're on.
6. **Channels:** click the channel button at the top (it shows the logo and name) to save each of your channels: logo, name, handle, call to action, links. Press **New channel** to add another. Each video remembers its channel, and every short in it shows that channel; pick a different card and press **Use for this video** to switch. A new video starts with the channel you used last.
7. **Your own lyrics / captions:** open **My lyrics** next to Transcript.
   - Paste your lines (one caption each), then press **Auto-sync**: Whisper is handed your exact lines and only works out *when* each one is sung (forced alignment), so repeated lines like "Now you…" land in the right place. A normal Whisper pass first finds lines it clearly hears, which lets it jump over instrumental breaks, and silent parts are skipped. Section labels like `[Chorus]` are skipped, and removed when you paste. Lines it couldn't hear get grey, guessed times; check those. Times you set yourself are kept.
   - Or time them by hand with **Tap to sync**: the video plays, and you press `Space` when each line starts (`⌫` undoes a tap, `Esc` stops and ends the last line).
   - You can also type times, set a line to the playhead, or import a timed `.lrc` / `.srt` file. **Export .lrc** saves the lines.
   - Once you have synced lyrics, shorts use them for captions instead of the transcript (people add lyrics because the transcript is wrong). A short where you picked **From transcript** on the Short tab keeps that choice; the My lyrics panel then shows **Use my lyrics on all shorts**. The words light up karaoke-style.
   - Tick **No punctuation** (in My lyrics) to show the captions without punctuation and symbols (`. , ! ? " * …`, Urdu `۔ ، ؟`, emoji). Apostrophes inside words stay ("don't"). Only the captions change; your lyrics text stays as you typed it.
8. **Fix captions** on the Short tab. With transcript captions, "Edit caption text" corrects the transcript, so every short gets the fix. With your lyrics, "Edit lyrics in this short" lists the short's lyric lines, and changes there are for **that short only**: edit a line, hide it with ✕ (↺ brings it back), or add a line just for this short with **+ Line at playhead**. Double-click a caption on the preview to jump there. Each row also has the line's **time**: type it, nudge it with ↑/↓ or the scroll wheel (0.1 s, Shift 0.5 s), or play the video and press **◎** when the line is sung. **Shift all lines** (−0.5 s … +0.5 s) moves the whole short's lyrics at once. A time fix is about when the line is sung, so it applies to that line everywhere (Auto-sync then keeps your time). My lyrics and the other shorts stay as they are; to change a line for every short, edit it in My lyrics. ⌘Z undoes.
9. **Render** gives you a 1080×1920 H.264/AAC MP4 that works on all three platforms. The **Post text** tab holds the title, description and hashtags for each platform. The first time you render a video, a Finder window asks **where to save** (change it any time under the Render button, or open the folder). Files are named after the video: `aye watan_r_1.mp4`, `aye watan_r_2.mp4`… where the number is the short's #. Rendering a short again replaces its file. While shorts render, a panel in the bottom-right corner shows each one with a picture, a live bar and where it's saved (Watch, Open folder, Try again). Shrink it to a pill with **–**.

**Undo / redo:** ↶ ↷ next to *+ New short*, or ⌘Z / ⇧⌘Z (Ctrl+Z / Ctrl+Y). It covers the shorts (times, moving, adding, deleting, titles, templates, positions, post text) and your lyrics (edits, timing, Auto-sync). Quick repeats like one drag count as one step. Rendered videos and the channel settings are not undone; a deleted short that comes back keeps its saved video.

## AI chat

This uses the same connection types as Appling and CoB:
- Claude Code (signed in)
- Codex CLI (signed in)
- Ollama
- any OpenAI-compatible API
- the Anthropic API

API keys are read from the environment variable you name in Settings. They are never saved to disk.

The chat can change the editor: add, trim or delete shorts, change titles or templates, write post text, and start renders. Every change is checked before it is applied, and the chat lists what it changed.

## Design notes

- This ffmpeg build has no `drawtext`/`subtitles`. All text, logos and captions are drawn by the browser canvas, using the same code as the live preview, and sent to ffmpeg as PNG layers. ffmpeg only composites them. So the preview matches the final video.
- Data lives in `./data` (projects, renders, custom templates, uploaded images, settings).

## License

Copyright (c) 2026 Syed Usama Khalid Bukhari (ub1979).

Licensed under **CC BY-NC-ND 4.0**: free for noncommercial use, with education and research as the intended audience. Attribution is required. Commercial use and sharing adapted versions are not licensed. See [LICENSE](LICENSE).
The code is source-available, not OSI open source.
