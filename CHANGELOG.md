# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.4.0, 30 December 2026

- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu. The keyboard works as before.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.

## 1.3.0, 29 December 2026

- Settings has a new line, Game sounds. Three kinds of sound can now each be
  on or off: the opening announcement, the sounds for blind players, and the
  game sounds. Turning one off never changes the other two.
- The opening announcement fits everybody. It no longer talks about listening.

## 1.2.1, 26 December 2026

- In the practice of windups, a guard that was up before the windup no longer
  stops the game with an error. You hear how early you were.

## 1.2.0, 25 December 2026

- The main menu now has Game type, which is original or extended. Play
  starts the original, or the extended game that is chosen in the line after
  Game type. Options has only the options of that type.
- The newer kinds of game are now called the extended games.

## 1.1.0, 25 December 2026

- The game now plays like Coleco's Head to Head Electronic Boxing of 1981: two
  lanes, a punch and a block, ten rounds, and a referee who counts. The rules
  and the way the computer boxes come from its patent and its manual. The
  speeds and beeps were measured in a video.
- One or two boxers at the same keyboard
- The sounds and speech for blind players are on. Turn them off in Settings,
  and only the sounds of the original are left.
- Options for speed and more. The original's own choices come first.
- The matches of version 1.0.0 are still here. Choose them in Options, under
  Kind of game.

## 1.0.0, 25 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- Matches against four opponents at three levels, a career, and matches for
  two who take turns
- Quick and power touches, a guard, quick steps, energy and balance
- Knockdowns, and a count with a bell to get up on
- Advanced moves: feints and counters
- A scripted player can win by ear alone
- Speech through JAWS, NVDA, other screen readers or Windows
- Stereo, or mono with ticks to count
- Practice, sound lessons and a sound quiz
- An opening announcement and the script that makes it
- A Windows installer
- Open source under the MIT License
