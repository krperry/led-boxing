# LED Boxing

Coleco's Head to Head Electronic Boxing of 1981, made again for blind and
sighted players. You can play it entirely by ear. Sighted players get a ring
made of lights. Both play the same game by the same rules. It is an abstract
game of lights and points.

Step into reach, punch, and hold up your block. Win more of the ten rounds
than your opponent, or knock them out. Two people can box each other at one
keyboard.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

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

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

The ring has 2 lanes and 9 rows. You start in your corner at the bottom, and
your opponent at the top. Press Space to start a round, and wait for the bell.

Each press of an arrow is one step. Up Arrow goes toward your opponent, and
Down Arrow goes back. Left and Right Arrow change the lane.

Space punches with your right arm. X blocks with your left arm, as long as you
hold it. You cannot walk or punch while you block.

You hear your opponent's feet. They come faster the closer you are. The sound
comes from the left or right if they are in the other lane, and from the
middle if they are in yours.

Two bells in the feet mean: punch now, it can land! A knock on wood means that
you are close enough, but a block is in the way. One lower bell means that you
are close enough, but in the wrong lane. With none of them, step closer.

From the left lane your punch reaches both lanes. From the right lane it
reaches only the right one. But in the right lane you can block every punch,
and in the left lane only one from the left.

A rising sound is your opponent's punch. It is very fast, as on the original,
so hold X before it comes. A punch pushes you back one step even if you block
it. It also knocks your block down: let go of X, and press it again.

A hit makes a boxer stagger for about a second. You hear a trill while your
opponent staggers. Step after them with Up Arrow and hit again before it ends!

In the first 3 rounds, three hits in a row knock a boxer down. So do two hits
in a row, twice, if they have not hit back between. After round 3, two hits in
a row are enough.

Then the referee counts. The number depends on the points: the farther you are
ahead, the longer your opponent stays down. At 10 it is a knockout, and the
match is over.

A hit is 1 point, a hit on a block is half a point, and a knockdown is 3
points. Hits on a boxer who already staggers bring no points. The one with
more points wins the round.

The computer boxes at levels 1 to 4 as an amateur and 5 to 8 as a pro. It gets
better when you win, and easier when you lose a round.

To ask: S for the score, D for where both of you are, T for the time, and G
for everything, also what both are doing.

With two boxers, player 1 uses the arrows, Period to punch and Comma to block.
Player 2 uses W, A, S and D, F to punch and G to block, and sees the ring from
the other end. High bells are for player 1, and low bells for player 2. The
keys 1 to 4 tell the score, the places, what both are doing, and the time.

| Key | What it does |
|---|---|
| Space bar | Start a round. Then punch. |
| Up and Down Arrow | One step toward your opponent, or back |
| Left and Right Arrow | Change the lane |
| X | Block, as long as you hold it |
| S | Score |
| D | Where both of you are, and whether your punch can land |
| T | Time left |
| G | Everything about the game, also what both are doing |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game type** is original or extended. Original is the game of the
   handheld. Extended has the newer games.
3. **Extended game** chooses one of the newer games. This line is there only
   when Game type is extended.
4. **Options** has the options of that type.
5. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Options of the original

- **Speed:** regular, half speed, 50 percent faster or super fast
- **Skill:** amateur or pro
- **Boxers:** 1 or 2
- **Rounds of the original:** 10, 5 or 3

Only games with the original's own choices, which are named first, count for
its high scores.

The sounds and speech for blind players are on at first. Turn them off in
Settings, under Sounds for blind players, and only the sounds of the handheld
are left.

[RESEARCH.md](RESEARCH.md) says how the original was studied and what is not
known.

## How to play the extended games

Set Game type to extended, and choose one under Extended game. Their practice
is in Options, under Practice.

1. Press the Space bar to start a round. Two low notes say get ready, and a
   bell says go.
2. Walk with the arrow keys toward the breathing. When it has a double bell in
   it, you are in reach.
3. Press the Space bar for a quick touch, or Z for a power touch.
4. When you hear a rising sound, your opponent is about to touch you. Hold X
   just before it ends.
5. If you go down, wait for a number with a bell. Then press the Space bar
   once.

## Keys of the extended games

| Key | What it does |
|---|---|
| Arrows | Walk. Hold one to keep going. |
| Space bar | Start a round. A quick touch: 1 point. Get up during a count. |
| Z | A power touch: 2 points, slower and more tiring |
| X | Guard, as long as you hold it, up to 0.8 seconds |
| C | A quick step away, or the way of the arrow you hold |
| V | A feint, with the advanced moves |
| S | Score |
| D | Where your opponent is, which of your touches reaches, and where you are |
| E | Energy and balance of both |
| G | What both are doing |
| T | Time left |
| K | Numbers of this match |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the match and open the game menu |

The question keys never change the match, and they work before a round starts
too.

## Rules of the extended games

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

## The extended games

- **Fight the computer:** the first opponent, standard level.
- **Easy match:** the same opponent with slower windups.
- **Challenging match:** the hardest opponent, with the advanced moves.
- **Career:** one opponent after the other, until you lose. It gets harder.
- **Two players, one after the other:** both fight the same opponent. The
  better result wins.
- **Custom match:** difficulty, opponent, moves, and more: rounds, their
  length, knockdowns and ties.
- **Practice:** moving around, scoring, reading one windup, reading mixed
  windups, getting up, and sparring. There are no clocks.

## Options of the extended games

The Custom match and the match for two players use these. Practice uses the
Difficulty and the Moves. The other matches have settings of their own.

- **Difficulty:** easy; standard; challenging. At first easy.
- **Opponent:** Steady Quill; Rapid Finch; Drifter Moss; Captain Volt. At
  first Steady Quill.
- **Moves:** simple; advanced. At first simple.
- **Rounds:** 1, 3 or 5. At first 3.
- **Seconds in a round:** 30, 60 or 90. At first 60.
- **Knockdowns:** on at first
- **Tied matches:** one more touch; stay a tie. At first one more touch.
- **Practice:** Moving around; Scoring; Reading one windup; Reading mixed
  windups; Getting up; Sparring; Practice guide.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, up and down | One step toward your opponent, or back. |
| Directional pad or left stick, left and right | Change the lane. |
| A | Start a round. Then punch. |
| B or Left trigger | Block, as long as you hold it. |
| X | Where both of you are, and whether your punch can land. |
| Y or Right trigger | Everything about the game, also what both are doing. |
| Left bumper | Time left. |
| Right bumper | Score. |

### The extended games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Walk. Hold one to keep going. |
| A | Start a round. A quick touch: 1 point. Get up during a count. |
| B | Guard, as long as you hold it, up to 0.8 seconds. |
| X | A power touch: 2 points, slower and more tiring. |
| Y | A quick step away, or the way of the arrow you hold. |
| Left bumper | A feint, with the advanced moves. |
| Right bumper | Where your opponent is, which of your touches reaches, and where you are. |
| Left trigger | Energy and balance of both. |
| Right trigger | Score. |
| Right stick, up and down | Choose one of these, and press the stick to do it: What both are doing; Time left; Numbers of this match. |

### The original game with two boxers

| Control | What it does |
| --- | --- |
| Directional pad or left stick | One step for each press. |
| A | Punch. Before a round: start it. |
| B | Block, as long as you hold it. |
| X | Where both are. |
| Y | What both are doing. |
| Left bumper | Time left. |
| Right bumper | Score. |
| Second controller | The second controller has the same buttons for player 2. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Boxing`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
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

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: the keys, words and sounds of the original
- `original.py`: starts the original or an extended game
- `game.py`: the rules of the extended games
- `duel.py`: the rules that all duels share, and the computer's side
- `bout.py`: keys, words and use of sounds that all duels share
- `cues.py` and `arena.py`: sounds and drawing that all duels share
- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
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

This is a fan-made game. It is not connected with Coleco, and contains no part
of its programs, manuals, recordings or artwork.
