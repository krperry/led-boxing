"""Coleco's boxing game, checked against its patent and manual."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import handheld
import main
import shell
from classic import (AMATEUR, ARM, BACK, COUNT, FORWARD, LEFT, LIVE, NUMBER,
                     OVER, PRO, REACH, READY, RIGHT, ROWS, SECONDS, STAGGER,
                     WAIT, Original, Rules)
from gamemenu import TYPE
from original import SPEED

LANDS = 2 * ARM + 0.02                   # from the press until it can land


def ring(you=(3, 0), other=(6, 1), round=1, boxers=2, **rules):
    """A round that is on, with both where we want them: row, lane."""
    game = Original(Rules(boxers=boxers, **rules), 1)
    game.begin()
    game.update(WAIT + 0.01)
    game.round = round
    for boxer, (row, lane) in zip(game.boxers, (you, other)):
        boxer.row, boxer.lane = row, lane
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


# ---- walking -------------------------------------------------------------
def test_the_start_and_the_steps():
    game = Original()
    assert not game.move(0, FORWARD) and game.state == READY
    a, b = game.boxers
    assert (a.row, a.lane, b.row, b.lane) == (0, 0, ROWS - 1, 1)
    game = ring((0, 0), (8, 1))
    a, b = game.boxers
    assert not game.move(0, BACK) and not game.move(0, LEFT)
    assert game.move(0, FORWARD) and game.move(0, RIGHT)
    assert (a.row, a.lane) == (1, 1)
    assert not game.move(1, LEFT) and game.move(1, RIGHT)
    assert game.move(1, FORWARD) and (b.row, b.lane) == (7, 0)


def test_they_never_come_closer_than_three():
    game = ring((3, 0), (7, 0))
    assert game.move(0, FORWARD) and not game.move(0, FORWARD)
    assert game.gap == REACH and kinds(game) == ["step", "close"]


# ---- punches and blocks --------------------------------------------------
@pytest.mark.parametrize("you, other, mine, theirs", [
    (0, 0, True, True), (0, 1, True, True),
    (1, 0, False, False), (1, 1, True, True)])
def test_the_right_lane_is_the_safe_one(you, other, mine, theirs):
    """Who can hit whom, for all lanes. Both have their safe lane on the
    right as they see it: lane 1 for you and lane 0 for the other."""
    game = ring((3, you), (6, other))
    assert game.can_hit(0) == mine and game.can_hit(1) == theirs
    for who in (0, 1):
        game = ring((3, you), (6, other))
        game.start_punch(who)
        game.update(0.5)
        assert game.boxers[who].score == (mine, theirs)[who]


@pytest.mark.parametrize("you, other, stopped", [
    (0, 0, True), (1, 1, True), (0, 1, False)])
def test_the_left_arm_cannot_block_the_other_lane(you, other, stopped):
    for who in (0, 1):
        game = ring((3, you), (6, other))
        game.block(1 - who, True)
        assert game.covered(1 - who) == stopped
        game.start_punch(who)
        game.update(LANDS)
        assert game.boxers[who].score == (0.5 if stopped else 1)


def test_the_time_of_a_punch():
    game = ring()
    game.start_punch(0)
    out = []
    for _ in range(round(6 * ARM / 0.01)):
        out.append(game.boxers[0].arm)
        game.tick()
    assert [out.count(n) for n in (1, 2, 3)] == [14, 14, 14]
    assert game.boxers[0].arm == 0
    game = ring((3, 0), (7, 0))
    game.start_punch(0)
    game.update(0.5)
    assert game.boxers[0].score == 0     # one step too far


def test_a_hit_pushes_back_and_a_second_one_brings_no_point():
    game = ring((3, 0), (6, 0))
    game.start_punch(0)
    game.update(LANDS)
    other = game.boxers[1]
    assert (game.boxers[0].score, other.row) == (1, 7) and other.stagger
    game.update(0.3)
    game.move(0, FORWARD)
    game.start_punch(0)
    game.update(LANDS)
    assert game.boxers[0].score == 1 and other.hits == 2
    game.update(STAGGER)
    assert not other.stagger and "steady" in kinds(game)


def test_a_block_is_knocked_down_and_must_be_raised_again():
    game = ring((3, 0), (6, 0))
    game.block(1, True)
    game.start_punch(0)
    game.update(LANDS)
    other = game.boxers[1]
    assert not other.blocking and other.row == 7 and not other.stagger
    game.update(1)
    assert not other.blocking
    game.block(1, True)
    assert other.blocking


def test_nobody_walks_or_punches_behind_a_block():
    game = ring()
    game.block(0, True)
    assert not game.move(0, BACK) and not game.start_punch(0)
    game.block(0, False)
    assert game.start_punch(0) and game.move(0, BACK)
    game.block(0, True)                  # after the punch it goes up
    assert not game.boxers[0].blocking
    game.update(0.5)
    assert game.boxers[0].blocking


def test_two_punches_from_the_left_lanes_meet():
    game = ring((3, 0), (6, 1))
    game.start_punch(0)
    game.start_punch(1)
    game.update(LANDS)
    a, b = game.boxers
    assert (a.score, b.score, a.row, b.row) == (0, 0, 2, 7)
    assert "clash" in kinds(game)


# ---- knockdowns ----------------------------------------------------------
def hit(game, who=0):
    """One hit, from wherever they stand."""
    a, b = game.boxers
    a.punch = b.punch = None
    a.row, a.lane, b.row, b.lane = 3, 0, 6, 0
    game.start_punch(who)
    game.update(LANDS)


def test_three_hits_in_a_row_in_the_first_rounds():
    game = ring()
    hit(game), hit(game)
    assert game.state == LIVE
    hit(game)
    assert game.state == COUNT and game.down == 1
    assert game.boxers[0].score == 1 + 3


def test_two_hits_in_a_row_twice():
    for answer in (False, True):
        game = ring()
        hit(game), hit(game)
        game.update(STAGGER + 0.1)
        if answer:                       # they hit back in between
            hit(game, 1)
            game.update(STAGGER + 0.1)
        hit(game), hit(game)
        assert (game.state == COUNT) == (not answer)


def test_two_hits_are_enough_after_round_three():
    game = ring(round=4)
    hit(game), hit(game)
    assert game.state == COUNT


@pytest.mark.parametrize("ahead, number", [
    (-6, 3), (0, 4), (3, 6), (9, 9), (11, 10), (30, 10)])
def test_the_count_follows_the_points(ahead, number):
    game = ring()
    game.boxers[0].score = 10 + ahead
    game.boxers[1].score = 10
    game.knock_down(game.boxers[1])
    game.update(ROWS + 12 * NUMBER)
    told = [e[1] for e in game.take_events() if e[0] == "number"]
    assert told == list(range(1, number + 1))
    assert game.knockout == (number == 10) == (game.state == OVER)
    if number < 10:
        assert game.boxers[0].row == 0   # sent to the corner
    else:
        assert game.winner == 0


# ---- rounds and levels ---------------------------------------------------
def test_ten_rounds_and_the_winner():
    game = Original(Rules(boxers=2))
    for number in range(1, 11):
        assert game.round == number
        game.begin()
        game.update(WAIT + 0.01)
        game.boxers[number % 3 == 0].score += 2
        game.update(SECONDS)
    assert game.state == OVER and game.won == [7, 3] and game.winner == 0


def test_a_tied_round_and_a_draw():
    game = Original(Rules(boxers=2, rounds=1))
    game.begin()
    game.update(WAIT + SECONDS + 0.1)
    assert game.state == OVER and game.won == [0, 0] and game.winner is None


def test_the_level_of_the_computer():
    def after(skill, level, a, b):
        game = Original(Rules(skill))
        game.level = level
        game.boxers[0].score, game.boxers[1].score = a, b
        game.end_round()
        return game.level
    assert after(AMATEUR, 1, 4, 0) == 3
    assert after(AMATEUR, 3, 9, 0) == 4 and after(AMATEUR, 1, 0, 9) == 1
    assert after(PRO, 5, 0, 1) == 5 and after(PRO, 7, 0, 9) == 6
    assert after(PRO, 6, 3, 3) == 6
    game = Original()
    game.boxers[0].score = 4
    game.raise_level(), game.raise_level()
    assert game.level == 2


def test_the_same_presses_give_the_same_match():
    def match(step):
        game = Original(Rules(PRO), 7)
        game.begin()
        for _ in range(60):
            for _ in range(round(0.5 / step)):
                game.update(step)
            game.move(0, FORWARD)
            game.start_punch(0)
        return ([b.score for b in game.boxers], game.ticks, game.level)
    assert match(0.01) == match(0.05) == match(0.25)


def test_the_computer_keeps_the_rules():
    for seed in range(12):
        game, dice = Original(Rules(PRO), seed), random.Random(seed)
        game.begin()
        for _ in range(4000):
            game.update(0.01)
            if game.ticks % 23 == 0:
                game.block(0, False)
                game.move(0, dice.choice((FORWARD, FORWARD, LEFT, RIGHT)))
                game.start_punch(0)
            assert game.gap >= REACH
            for boxer in game.boxers:
                assert 0 <= boxer.row < ROWS and boxer.lane in (0, 1)
                assert not (boxer.blocking and boxer.punch is not None)


# ---- the app -------------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


def play(app, **options):
    app.chosen.update(options)
    app.start_original(seed=1)
    return app.original


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def fight(app, you=(3, 0), other=(6, 0), **options):
    """A round against a computer that does nothing."""
    hand = play(app, **options)
    hand.game.computer = lambda: None
    press(app, pygame.K_SPACE)
    run_for(app, (WAIT + 0.02) / hand.pace)
    for boxer, (row, lane) in zip(hand.game.boxers, (you, other)):
        boxer.row, boxer.lane = row, lane
    app.played.clear()
    return hand.game


def test_play_starts_the_original(app):
    assert app.chosen[TYPE] == main.ORIGINAL and app.indicators
    app.actions()["Play"]()
    assert isinstance(app.original, handheld.Handheld)
    assert app.spoken[-1].endswith("Round 1 of 10, level 1. Press Space to "
                                   "start.")
    app.draw()


def test_a_fight_by_keyboard(app):
    game = fight(app, (2, 0), (6, 0))
    press(app, pygame.K_UP)
    assert game.boxers[0].row == 3 and heard(app, "my_step")
    press(app, pygame.K_SPACE)
    run_for(app, 0.3)
    assert game.boxers[0].score == 1
    assert heard(app, "body_hit") and heard(app, "hit_one")
    app.key(pygame.K_x)
    run_for(app, 0.2)
    assert game.boxers[0].blocking
    app.key_up(pygame.K_x)
    assert not game.boxers[0].blocking


def test_the_feet_tell_what_a_punch_can_do(app):
    def feet(you, other, blocks=False):
        game = fight(app, you, other)
        if blocks:
            game.block(1, True)
        run_for(app, 1.2)
        return heard(app, "his_feet")[-1][2]
    assert feet((3, 0), (6, 0)) == feet((3, 0), (6, 1)) == "open"
    assert feet((3, 1), (6, 0)) == "lane" and feet((2, 0), (6, 0)) == ""
    assert feet((3, 0), (6, 0), True) == "guard"
    assert feet((3, 0), (6, 1), True) == "open"


def test_the_feet_are_faster_when_near(app):
    counts = []
    for row in (8, 6, 4):
        fight(app, (1, 0), (row, 0))
        run_for(app, 5)
        counts.append(len(heard(app, "his_feet")))
    assert counts[0] < counts[1] < counts[2]


def test_the_sound_of_a_punch_ends_where_it_lands(app):
    for speed in ("regular", "half speed"):
        game = fight(app, **{SPEED: speed})
        game.start_punch(1)
        app.original.show_events()
        length = heard(app, "his_punch")[0][2]
        took = 0.0
        while not heard(app, "took_one"):
            app.update(0.01)
            took += 0.01
        assert took == pytest.approx(length, abs=0.035)


def test_a_key_held_since_the_signal_blocks_at_the_bell(app):
    hand = play(app)
    press(app, pygame.K_SPACE)
    app.key(pygame.K_x)
    assert not hand.game.boxers[0].blocking
    run_for(app, WAIT + 0.02)
    assert hand.game.boxers[0].blocking
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    assert app.page == "Game menu" and not hand.game.boxers[0].blocking


def test_a_knockdown_a_knockout_and_the_high_score(app):
    game = fight(app)
    game.boxers[0].score = 20
    game.knock_down(game.boxers[1])
    spoken = len(app.spoken)
    run_for(app, 8)
    assert len(app.spoken) == spoken     # the count is heard, not spoken
    app.draw()
    run_for(app, 6)
    assert "Knockout in round 1! You are the champion! A new high score!" \
        in app.spoken[-1]
    assert app.records == {"original amateur": 10}
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_other_options_do_not_count_for_the_high_score(app):
    for options in ({SPEED: "half speed"}, {handheld.ROUNDS: "3"}):
        app.chosen.update({SPEED: "regular", handheld.ROUNDS: "10"})
        game = fight(app, **options)
        game.knockout = True
        game.end(0)
        app.original.show_events()
        assert app.records == {}


def test_the_end_of_a_round_is_told(app):
    game = fight(app)
    game.boxers[0].score, game.boxers[1].score = 2.5, 1
    run_for(app, SECONDS + 1.5)
    assert app.spoken[-1] == (
        "You win round 1. You 2.5, the computer 1. Rounds won: 1 to 0. "
        "Round 2 of 10, level 1. Press Space to start.")


def test_two_boxers_at_one_keyboard(app):
    game = fight(app, (3, 0), (7, 1), **{handheld.BOXERS: "2"})
    press(app, pygame.K_w)
    assert game.boxers[1].row == 6
    press(app, pygame.K_d)               # their right is your left
    assert game.boxers[1].lane == 0
    app.key(pygame.K_g)
    assert game.boxers[1].blocking
    app.key_up(pygame.K_g)
    press(app, pygame.K_f)
    run_for(app, 0.5)
    assert game.boxers[1].score == 1
    press(app, pygame.K_UP, pygame.K_UP, pygame.K_PERIOD)
    run_for(app, 0.5)
    app.key(pygame.K_COMMA)
    assert game.boxers[0].blocking
    for key in (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4):
        press(app, key)
        assert app.spoken[-1]
    app.draw()


def test_questions_change_nothing(app):
    game = fight(app)
    before = (game.ticks, [vars(b).copy() for b in game.boxers])
    for key in (pygame.K_s, pygame.K_d, pygame.K_l, pygame.K_p, pygame.K_t,
                pygame.K_g):
        press(app, key)
        assert app.spoken[-1]
    press(app, pygame.K_d)
    assert app.spoken[-1].startswith("In reach. Your punch can land.")
    assert (game.ticks, [vars(b) for b in game.boxers]) == before


def test_without_the_added_sounds_only_the_original_is_left(app, monkeypatch):
    app.chosen[shell.INDICATORS] = "off"
    game = fight(app)
    really = {}
    for name, channel in app.channels.items():
        really[name] = 0

        def count(sound, loops=0, name=name):
            really[name] += 1
        monkeypatch.setattr(app, "channels", {
            **app.channels, name: type("C", (), {
                "play": staticmethod(count), "stop": lambda self: None,
                "set_volume": lambda self, *v: None})()})
    press(app, pygame.K_DOWN, pygame.K_UP, pygame.K_SPACE)
    run_for(app, 1)
    assert game.boxers[0].score == 1
    assert {n for n, count in really.items() if count} == {"yours", "arcade"}


# ---- a player who only hears ---------------------------------------------
class Ears:
    """Knows only the sounds, and needs 0.3 seconds to answer one.

    Holds the block while waiting. After a hit: a step, and another punch.
    """
    LANES = (pygame.K_LEFT, pygame.K_RIGHT)

    def __init__(self, app, seed):
        self.app, self.dice = app, random.Random(seed)
        self.heard, self.todo = 0, None

    def answer(self, name, *details):
        """The keys to press after a sound."""
        if name == "hit_one":
            return pygame.K_UP, pygame.K_SPACE
        if name != "his_feet":
            return None
        if details[0] == "open":
            return (pygame.K_SPACE,)
        if details[0] in ("guard", "lane"):
            return (self.dice.choice(self.LANES),)
        return (pygame.K_UP,)

    def listen(self):
        now = self.app.game.ticks
        for sound in self.app.played[self.heard:]:
            keys = self.answer(*sound[1:])
            if keys and (not self.todo or sound[1] == "hit_one"):
                self.todo = now + 30, keys
        self.heard = len(self.app.played)
        if self.todo and self.todo[0] <= now:
            self.app.key_up(pygame.K_x)
            press(self.app, *self.todo[1])
            self.app.key(pygame.K_x)
            self.todo = None


def test_a_player_who_only_hears_wins_most_amateur_matches(app):
    won = 0
    for seed in range(6):
        app.start_original(seed=seed)
        ears = Ears(app, seed)
        while app.game.state != OVER:
            if app.game.state == READY:
                app.played.clear()
                ears.heard, ears.todo = 0, None
                press(app, pygame.K_SPACE)
            app.update(0.01)
            ears.listen()
        won += app.game.winner == 0
    assert won >= 4


def test_every_lesson_plays_and_differs(app):
    made = {}
    for words, group, name, details, side in app.learn_items():
        side, reach = side if isinstance(side, tuple) else (side, 3)
        app.play(group, name, *details, side=side, reach=reach)
        made.setdefault(app.sound(name, *details, side=side,
                                  reach=reach).get_raw(), []).append(words)
    assert not [same for same in made.values() if len(same) > 1]
