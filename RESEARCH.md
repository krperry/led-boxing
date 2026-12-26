# Research

The game that Play starts is Coleco's Head to Head Electronic Boxing of 1981.
This says what is known about it, how it was found, and what is a guess.

## Sources

Read on 25 December 2026:

- **Patent:** [US 4366960](https://patents.google.com/patent/US4366960A/en) by
  Bromley, Mecklenburg and Rosenfeld, filed on 16 July 1981. It tells nearly
  all rules, and how the computer decides. A related one is [US
  4398717](https://patents.google.com/patent/US4398717A/en).
- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Coleco-H2HBoxing)
- **Video:** [YouTube,
  wSfB9ceFp5M](https://www.youtube.com/watch?v=wSfB9ceFp5M), the original
  program in the MAME emulator, used for the speeds and beeps
- **Video:** [YouTube,
  38h5HLwSmsk](https://www.youtube.com/watch?v=38h5HLwSmsk), two people at a
  real one, used for the pace of the count
- [MAME's
  driver](https://github.com/mamedev/mame/blob/master/src/mame/handheld/hh_tms1k.cpp),
  for the buttons

In the emulator video, a script read every light in every frame.

## How it plays

| Fact | Finding | Source |
|---|---|---|
| Lights | 2 rows of 9 bodies, 3 rows of 8 arms, and 2 digits | patent, video |
| Arms | the right one punches, the left one blocks | patent, manual |
| Nearest distance | two empty places between the boxers | patent |
| A punch | about 0.4 s: one light, two, three, and back | video |
| A punch from the left lane | reaches both lanes; from the right one only the same lane | patent |
| A block | stops a punch in its own row of arms, is knocked down by it, and must be raised again | patent |
| Walking | one step for each press, but not behind a block | patent |
| A hit | pushes back one place; the boxer staggers for about 1.1 s | patent, video |
| Two punches that meet | both are pushed back, and nobody scores | patent |
| Points | a hit 1, a hit on a block 0.5, a knockdown 3; none for a hit on a staggering boxer | patent |
| Knockdown, rounds 1 to 3 | three hits in a row, or twice two, without an answer | patent |
| Knockdown, later | two hits in a row | patent |
| The count | half the difference of the points, plus 3; at least 3; at 10 a knockout | patent |
| A number of the count | about 0.87 s | video |
| A round | about 40 s; 10 rounds | patent, manual |
| Levels | amateur 1 to 4, pro 5 to 8; a level up for each 2 points ahead, one down after a lost round | patent, manual |
| The computer | closes in, attacks, defends and counters, with the chances told in the patent | patent |
| Beeps | a step 605 or 468 Hz, a hit 384 Hz, a hit on a block 1041 Hz, the referee 484 Hz | video |

## Guesses

- How long the computer waits between two decisions. Here it is 1 second at
  level 1, and 0.06 less for each level. In the video it was mostly between
  0.7 and 1.3 seconds.
- How far ahead you must be before the computer gets better during a round.
  Here it is 4 points.
- Where the boxers stand after a count. Here the one who stood is in the
  corner, and the other where they fell.
- The sound of a knockdown. There is none in the video.

## Not in the original

- Other speeds, and 3 or 5 rounds. You start each round yourself, so that you
  can hear the score first.
- The original plays the Gillette "Look Sharp" march. That tune may not be
  free to use, so it was left out. Here there is a short fanfare of our own.
- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.

## The new kinds of game

They are not from any handheld. These are their own ideas:

- A square ring of 7 by 7, instead of two lanes
- Quick and power touches with windups that can be heard, a guard with a time
  limit, energy and balance
- A count where one press on a bell is enough
- Four opponents with names and habits of their own
- The colours, shapes, layout and every sound

### Where they differ from their plan

- The windups of the prompt, 0.25 and 0.45 seconds, are used as a base. On
  every level they are stretched for both sides. A scripted player who needs
  four tenths of a second to react could stop almost nothing at 0.33 seconds,
  and that would have made the challenging level a matter of luck for anyone
  who listens.
- X holds the guard up, and C steps away. The prompt leaves the keys open.

## How others made fighting games accessible

Read on 25 December 2026:

- [TheGamer on the sound options of Street Fighter
  6](https://www.thegamer.com/street-fighter-6-audio-accessibility-options/),
  by Sean Murray, 2022
- [AFB AccessWorld on Mortal Kombat, part
  1](https://afb.org/aw/fall2025/mortal-kombat-accessibility-1), by Dmitriy
  Lazarev, 2025
- [Inverse on Mortal Kombat
  1](https://www.inverse.com/gaming/mortal-kombat-1-accessibility), by Grant
  Stoner
- [DareFightingICE, a fighting game with a sound design for blind
  players](https://arxiv.org/abs/2203.01556), 2022
- [PunchPulse, boxing in virtual reality for blind
  players](https://arxiv.org/abs/2508.02610), 2025
- [Boxing in virtual reality with blind players, CHI
  2025](https://techandpeople.github.io/downloads/2025_chi_vrboxing.pdf), by
  Furtado and others
- [My Zelda Cane, on what blind players need in an action
  game](https://arxiv.org/abs/2301.08031), CHI 2023, by Gonçalves and others
- [Cyght, a fighting game played by
  sound](https://magesinstitute.itch.io/cyght)

What they say, and what this game does with it:

| What was found | What the new kinds of game do |
|---|---|
| Street Fighter 6 beeps to tell how far the opponent is. | The opponent breathes, faster as they get nearer. |
| Street Fighter 6 can tell whether a landed attack was low, middle or high. | The breath bends up or down to tell where they are. |
| Clear left and right, and a sound of its own for every move, let blind players follow Mortal Kombat long before it had any accessibility options. | Every windup, touch, block and miss has its own sound. The opponent is heard from their own side. |
| Mortal Kombat 1 has a cue for the exact place where something can be used. | A double bell in the breath means: now you reach them. |
| The blind competitor Carlos Vasquez describes a sound that approaches and goes away as the fight does. | Their steps go up when they come closer, and down when they go away. |
| Players learned by letting a training dummy repeat one attack until they had it. | Practice repeats one windup, and says how early or late your guard was. |
| DareFightingICE has a heartbeat for low health and an alert for the border. | A heartbeat tells low energy, and a thud the edge. |
| In DareFightingICE, loud special moves could cover everything else. | Each kind of sound has one channel, and the opponent is quiet while a windup sounds. |
| PunchPulse warns before a punch lands, makes other sounds softer, and took out the crowd because it hid the cues. | The rising sound lasts exactly as long as the windup, and ends at the touch. There is no crowd. |
| PunchPulse found directions like those of a clock hard to follow at speed. | No directions are spoken during play. |
| In the study at CHI 2025, players could not tell whether they had hit or defended. | Six different sounds: touch, block and miss, for each side. |
| Players there asked for fewer and clearer sounds, and for directions that are exaggerated. | Quick, power and feint are the only windups. Left and right use the full width of the speakers. |
| My Zelda Cane reports that too many sounds at once overwhelm, that bumps need a sound, and that long lists of sounds are hard to remember. | Bumps can be heard. Learn the sounds, a quiz and practice teach a few sounds at a time. |

DareFightingICE was tested with sighted people who could not see the screen,
and not with blind players. PunchPulse worked with 6 blind or low-vision
people. So these are good hints, and not proof. This game has not been tested
by blind players yet either.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. Its beeps
are made again from arithmetic. The patent, the manual and the videos were
only used to learn how it plays.
