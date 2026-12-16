# Humanoids 2026 · YAHMP presentation

**What Matters in Humanoid General Motion Tracking? An Empirical Study**  
Fabio Amadio and Enrico Mingo Hoffman

Open [presentation.html](presentation.html) in Chrome and enter fullscreen
for a 16:9 view. The deck runs offline without installation. Right/down arrows
reveal the next step or advance to the next slide. Left/up arrows go back.
Horizontal swipes also work. Videos start muted when their slide or reveal
becomes visible and pause when hidden. Use the native controls to pause,
replay, or seek.

## Repository contents

- `presentation.html` contains the slides, captions, and references.
- `style.css` and `navigation.js` provide the shared layout, navigation, and video playback.
- `media/` contains only the assets used by the deck, including print posters.
- `speaker-script.md` contains the current talk script.
- `sources/` contains the conference paper.
- `scripts/` contains the scripts for regenerating diagrams and plots.

The original video archives and previous Lyon/JNRH presentation materials are not part of this presentation repository. The slide videos are self-contained in `media/`.

## Regenerate the five SVG figures

From the repository root, run the following in a Python environment.
The scripts use Matplotlib and fontTools. The comparison plot reads
`fonts/satoshi_regular.woff`. All other media are static assets.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/draw_action_diagrams.py
python3 scripts/draw_motion_reference_diagrams.py
python3 scripts/plot_twist2_comparison.py
```

## Edit and print

Edit slide order, text, and references in `presentation.html`. Add slides
as `<section class="slide">` elements inside `#presentation` and update
the visible numbers and timing estimates. Use `style.css` for shared
layouts and `navigation.js` for navigation and playback. Keep the original
papers and media in `sources/`.

Use `class="hidden"` for a reveal. On the same slide, elements with the
same `data-reveal-group` open with one press of the arrow key.

Use **Ctrl+P** for a 16:9 PDF with one page per slide. **Alt+Shift+E** retains
each progressive reveal as its own page when reveals are present. Use the
320 × 180 mm page size, enable background graphics, and disable browser headers
and footers. Videos print as stills.

See [AGENTS.md](AGENTS.md) for the Humanoids presentation guidelines.
