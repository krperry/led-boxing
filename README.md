# LED Boxing

A boxing game in a small ring of lights, in the style of old LED handhelds.
Hear your opponent breathe, step into reach, score with quick and power
touches, and guard just before theirs land. You can play it entirely by ear.
Sighted players get a ring made of lights. Both play the same game by the same
rules. It is an abstract arcade game: lights, points and balance, and nobody
gets hurt.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-boxing/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Practice, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Press the Space bar to start a round. Two low notes say get ready, and a
   bell says go.
2. Walk with the arrow keys toward the breathing. When it has a double bell in
   it, you are in reach.
3. Press the Space bar for a quick touch, or Z for a power touch.
4. When you hear a rising sound, your opponent is about to touch you. Hold X
   just before it ends.
5. If you go down, wait for a number with a bell. Then press the Space bar
   once.

## Keys

| Key | What it does |
|---|---|
| Arrows | Walk. Hold one to keep going. |
| Space bar | Start a round. A quick touch: 1 point. Get up during a count. |
| Z | A power touch: 2 points, slower and more tiring |
| X | Guard, as long as you hold it, up to 0.8 seconds |
| C | A quick step away, or the way of the arrow you hold |
| V | A feint, with the advanced moves |
| S | Score |
| L | Where your opponent is, which of your touches reaches, and where you are |
| E | Energy and balance of both |
| P | What both are doing |
| T | Time left |
| K | Numbers of this match |
| Backspace | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the match and open the game menu |

The question keys never change the match, and they work before a round starts
too.

## Rules

- The ring has 7 columns and 7 rows. You always face your opponent. Nobody can
  walk through the other, or out of the ring.
- Three rounds of 60 seconds. The side with more points wins the round. Two
  rounds win the match.
- After a tied match, the next one who scores wins.
- A touch reaches the next square, also diagonally.

| | Windup | It can score for | Recovery | Points | Energy | Balance it takes |
|---|---|---|---|---|---|---|
| Quick | 0.25 seconds | 0.10 seconds | 0.35 seconds | 1 | 7 | 9 |
| Power | 0.45 seconds | 0.15 seconds | 0.60 seconds | 2 | 16 | 18 |

- Windups last longer on every level, for both sides: 2.4 times as long on
  easy, 2 times on standard and 1.7 times on challenging.
- A guard that is up when the touch comes stops it, whichever side it comes
  from. Then it needs 0.35 seconds before it can go up again.
- A touch that scores stops the windup of the other. If both come at the same
  moment, both score.
- A step takes 0.26 seconds, and a quick step can be used once a second.
- Energy goes from 100 to 0. Everything costs some, and it comes back while
  you stand or walk. It is full again at each round.

### Balance and the count

Every touch takes balance, and it slowly comes back. Without balance, a boxer
goes down. The match stops, and a count begins, one number a second.

- The numbers 4, 6 and 8 have a bell. Press the Space bar within 0.8 seconds
  after one of them, and you are up, with all of your balance.
- Pressing at a wrong moment costs nothing, so there is no need to press fast
  or often.
- At 10 the match is over. It is also over when a boxer goes down for the
  third time.
- The computer gets up at 4 the first time, and at 6 the second time.
- If both would go down at once, nobody does.

Knockdowns can be turned off in a custom match.

### Advanced moves

- V is a feint. It starts like a quick touch, but its sound drops, and it
  cannot score. It costs little.
- A touch that lands while the other side recovers scores 1 point more.
- The computer uses both too.

### The opponents

- **Steady Quill** waits behind a guard, then answers.
- **Rapid Finch** is quick and busy, and seldom guards.
- **Drifter Moss** circles around you and steps away.
- **Captain Volt** does a bit of everything.

They follow the same rules as you, pay the same energy, and react only to what
you can be seen and heard doing. Before they react, they need between 0.25 and
0.5 seconds, depending on the level. They do not know which keys you press.

## Kinds of matches

- **Fight the computer:** the first opponent, standard level.
- **Easy match:** the same opponent with slower windups.
- **Challenging match:** the hardest opponent, with the advanced moves.
- **Career:** one opponent after the other, until you lose. It gets harder.
- **Two players:** both fight the same opponent, one after the other. The
  better result wins.
- **Custom match:** difficulty, opponent, moves, and more: rounds, their
  length, knockdowns and ties.
- **Practice:** moving around, scoring, reading one windup, reading mixed
  windups, getting up, and sparring. There are no clocks.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Boxing`.

- Sounds for blind players: on or off. When off, a game has only the arcade
  sounds and no speech.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono replaces left and right with ticks that you
  can count.
- Pulse of the opponent: on or off. When off, you hear only steps, windups and
  results.
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBoxingSetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `game.py`: the rules, with no sound, picture or keys
- `duel.py`: the rules that all duels share, and the computer's side
- `bout.py`: keys, words and use of sounds that all duels share
- `cues.py` and `arena.py`: sounds and drawing that all duels share
- `engine.py`: the steady clock under the rules
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Boxing is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a new game in the style of old LED handhelds. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
