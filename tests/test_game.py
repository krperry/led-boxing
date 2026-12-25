"""What only boxing has: balance, knockdowns, the count and counters."""
import pytest
from test_duel import QUICK, SLOW, Still, apart, fight, kinds

from duel import FULL, LIVE, OVER, READY, RECOVERY, SET, SET_TIME
from engine import TICK
from game import (BEAT, COUNT, LAST, OUT, RISE, WINDOW, Game, Rules)


def test_the_ring_and_the_match():
    assert (Game.SPORT.columns, Game.SPORT.rows) == (7, 7)
    assert (Rules().rounds, Rules().seconds) == (3, 60.0)
    assert (QUICK.points, SLOW.points) == (1, 2)
    assert SLOW.windup > QUICK.windup and SLOW.recovery > QUICK.recovery
    assert SLOW.cost > QUICK.cost


def test_in_reach_diagonally_too():
    for place, reach in (((4, 4), True), ((4, 5), False), ((5, 3), False)):
        game = fight()
        game.fighters[0].place, game.fighters[1].place = (3, 3), place
        assert game.reaches(QUICK) == reach


def test_a_touch_does_not_stop_the_round():
    game = fight(gap=1)
    game.act(0, 0)
    game.update(1)
    assert game.score == [1, 0] and game.state == LIVE


def test_a_counter_scores_one_more_only_with_the_advanced_moves():
    for advanced in (False, True):
        game = fight(gap=1, advanced=advanced)
        game.fighters[1].phase, game.fighters[1].left = RECOVERY, 5.0
        game.act(0, 0)
        game.update(1)
        assert game.score == [2 if advanced else 1, 0]


def test_a_feint_never_scores():
    game = fight(gap=1, advanced=True)
    assert game.act(0, 2)
    game.update(1)
    assert game.score == [0, 0] and "touch" not in kinds(game)
    assert game.fighters[0].energy > FULL - 4.1


# ---- balance -------------------------------------------------------------
def test_touches_take_balance_and_time_brings_it_back():
    game = fight(gap=1, level="easy")
    game.act(0, 1)
    game.update(game.windup_time(SLOW) + 2 * TICK)
    low = game.balance[1]
    assert FULL - SLOW.push <= low < FULL - SLOW.push + 1
    game.update(2)
    assert low < game.balance[1] < FULL
    assert game.balance[0] == FULL


def knock(game, who):
    """The other one touches, and this one has no balance left."""
    apart(game, 1)
    game.balance[who] = 1.0
    game.act(1 - who, 0)
    game.update(game.windup_time(QUICK) + 2 * TICK)
    game.take_events()


def test_without_balance_someone_goes_down():
    game = fight()
    knock(game, 0)
    assert game.state == COUNT and game.down == 0
    before = [f.place for f in game.fighters], list(game.score), game.clock
    game.hold((1, 0))
    assert not game.act(1, 0)
    game.update(3)
    assert before == ([f.place for f in game.fighters], game.score,
                      game.clock)


def test_both_down_at_once_means_nobody_is():
    game = fight(gap=1)
    game.balance = [1.0, 1.0]
    game.act(0, 0)
    game.act(1, 0)
    game.update(game.windup_time(QUICK) + 2 * TICK)
    assert game.state == LIVE and game.score == [1, 1]
    assert game.balance == [pytest.approx(LAST, abs=0.2)] * 2


def test_knockdowns_can_be_turned_off():
    game = fight(gap=1, knockdowns=False)
    game.balance[1] = 1.0
    game.act(0, 0)
    game.update(1)
    assert game.state == LIVE and game.score == [1, 0]


# ---- the count -----------------------------------------------------------
def test_the_bell_rings_at_4_6_and_8_and_every_beat_is_a_second():
    game = fight()
    knock(game, 0)
    times, bells = [], []
    for step in range(1200):
        game.update(TICK)
        for event in game.take_events():
            if event[0] == "count":
                times.append(step * TICK)
                bells += [event[1]] if event[2] else []
    assert bells == list(RISE) and len(times) == OUT
    assert all(b - a == pytest.approx(BEAT, abs=0.011)
               for a, b in zip(times, times[1:]))
    assert game.state == OVER and game.winner == 1


@pytest.mark.parametrize("number", RISE)
def test_getting_up_needs_one_press_after_a_bell(number):
    for late, works in ((0.0, True), (WINDOW - 0.05, True),
                        (WINDOW + 0.05, False)):
        game = fight()
        knock(game, 0)
        while game.count < number:
            game.update(TICK)
        game.update(late)
        game.press_up()
        assert (game.state == SET) == works
        if works:
            assert game.balance[0] == FULL
            assert [f.place for f in game.fighters] == list(
                Game.SPORT.starts)
            game.update(SET_TIME)
            assert game.state == LIVE


def test_pressing_at_the_wrong_time_costs_nothing():
    game = fight()
    knock(game, 0)
    for _ in range(20):
        game.press_up()
    assert kinds(game) == ["too soon"] * 20
    while not game.bell:
        game.update(TICK)
    game.press_up()
    assert game.state == SET


def test_the_computer_gets_up_later_each_time():
    counts = []
    game = fight()
    for _ in range(2):
        knock(game, 1)
        game.press_up()                      # not your count
        while game.state == COUNT:
            counts.append(game.count)
            game.update(TICK)
        game.update(SET_TIME)
        game.rival = Still()
    assert counts.count(4) and max(counts) == 5


def test_three_knockdowns_end_the_match():
    game = fight()
    for _ in range(2):
        knock(game, 1)
        while game.state != LIVE:
            game.update(TICK)
    knock(game, 1)
    assert game.state == OVER and game.winner == 0


def test_balance_is_full_again_in_the_next_round():
    game = fight()
    game.balance = [20.0, 30.0]
    game.clock = 0.0
    game.update(0.02)
    assert game.state == READY and game.balance == [FULL, FULL]


def test_a_tie_can_stay_a_tie():
    game = fight(rounds=1, extra=False)
    game.clock = 0.0
    game.update(0.02)
    assert game.state == OVER and game.winner is None


def test_practice_of_the_count():
    game = Game(Rules(drill="count"), 1)
    for well in (True, False):
        game.begin()
        assert game.state == COUNT
        while game.state == COUNT:
            game.update(TICK)
            if well and game.bell:
                game.press_up()
        assert game.state == READY
        assert ("up", 0, well) in game.take_events()
