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
- `sources/` contains the conference paper, YAHMP pipeline figure, and evaluation CSVs used to regenerate the tracking plot.
- `scripts/` contains the scripts for regenerating diagrams and plots.

The original video archives and previous Lyon/JNRH presentation materials are not part of this presentation repository. The slide videos are self-contained in `media/`.

## Edit and print

Regenerate the optional tracking boxplots with `python3 scripts/plot_tracking_ablations.py`
using Python with Matplotlib and NumPy. The script reads four CSVs in
`sources/evaluations/` copied from YAHMP's `assets/logs/hum2026_cross_eval/`.
The original run IDs are `m9b6wla7` (Nominal), `6j0rl3lu` (Pos-ref-only),
`ecv01j9q` (No history), and `s3dqxo63` (History-20).
The SVG shows three panels from the Fig. 2 comparison with the original
policy colors, nominal medians, and 1.5-IQR whiskers. Significance annotations
are omitted in the projection version. The generated SVG is local.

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
