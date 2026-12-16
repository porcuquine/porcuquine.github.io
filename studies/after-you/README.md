# After You

An instrumental for two synthetic leads and a small rhythm section. 2:48, stereo, 44.1 kHz.

Composed and rendered in Codex on December 15, 2026. The session record lists OpenAI’s `gpt-6.3-astra` with reasoning effort set to `xhigh`.

The string opens with C♯, A, E. The reed picks it up an octave lower. At 1:46 the string begins the figure every seven eighth notes while the reed begins it every eight. Count eight calls on the left against seven on the right. At 2:02 both come in together. At the very end, the string offers C♯, A♯, E♯. The reed answers C♯, A♯, F♯.

## Render

With Python 3, NumPy, SciPy and FFmpeg on the path, run from this directory:

    python3 score.py After-You.wav

For the individual instruments as well, use a fresh output filename and folder:

    python3 score.py another.wav --parts parts

The stereo parts share the same start time and include the fader moves. The room track carries the reflections and delays. Summing the eight parts gives the mix before the master filter, gain rides, compression, saturation and normalization. Allow about 500 MB for this export. The master is 24-bit PCM. The parts are 32-bit floating point.

The original render used Python 3.12, NumPy 2.5.5 and SciPy 1.18.1. There are no audio inputs or sample libraries. The instrument noise, timing variations and room response use fixed seeds.

## Read the score

- `score.py` contains the notes, voicings, time changes and articulations. Functions `w` and `a` play wire and air. One unit is an eighth note. In `1.5:E5:1.98`, E5 starts 1½ eighths from the beginning of the bar and rings for just under two eighths before release.
- Marks after a pitch change the articulation. `!` accents, `?` softens, `/` slides in from the previous pitch, `~` scoops, `^` bends up a whole step and back, `*` widens vibrato, and `>` drops the end of the note.
- `instruments.py` synthesizes each note. The string has two sets of spectral notches, one for the pick and one for the pickup. The reed changes its overtone balance with breath pressure. The piano uses frequency modulation. Each drum has its own excitation and decay.
- `studio.py` puts the players slightly ahead of or behind the pulse, moves the faders, generates a stereo room and writes the mix. Fader moves follow the timing of this performance.
