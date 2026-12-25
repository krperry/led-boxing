"""Keys, sounds and words that only boxing has."""
import pygame
from helpers import heard, run_for
from test_bout import app, go, press                           # noqa: F401

from game import COUNT, OVER, SET, Rules


def fall(app, who):                                            # noqa: F811
    go(app, gap=1, rounds=3)
    app.game.knock_down(who)
    app.show_events()


def test_getting_up_by_ear(app):                               # noqa: F811
    fall(app, 0)
    assert heard(app, "down") == [("result", "down", 0)]
    press(app, pygame.K_SPACE)
    assert app.game.state == COUNT and heard(app, "locked")
    while not any(sound[3] for sound in heard(app, "count")):
        run_for(app, 0.05)
    press(app, pygame.K_SPACE)
    assert app.game.state == SET and heard(app, "up")


def test_nothing_is_said_during_the_count(app):                # noqa: F811
    fall(app, 0)
    count = len(app.spoken)
    run_for(app, 9)
    assert len(app.spoken) == count and app.game.state == COUNT
    assert "Space bar once" in app.what_to_do()
    app.draw()


def test_the_end_by_a_count(app):                              # noqa: F811
    fall(app, 0)
    run_for(app, 14)
    assert app.game.state == OVER
    assert "You were counted out." in app.spoken[-1]
    fall(app, 1)
    app.game.downs[1] = 2
    app.game.state = "live"
    app.game.knock_down(1)
    run_for(app, 3)
    assert "Steady Quill was down three times. You win the match!" in \
        app.spoken[-1]


def test_escape_stops_the_count(app):                          # noqa: F811
    fall(app, 0)
    app.key(pygame.K_ESCAPE)
    before = app.game.count
    run_for(app, 5)
    assert app.page == "Game menu" and app.game.count == before


def test_balance_can_be_asked_for(app):                        # noqa: F811
    go(app)
    app.game.balance = [40.0, 71.0]
    press(app, pygame.K_e)
    assert app.spoken[-1].endswith("Your balance: 40. Steady Quill: 71.")


def test_the_custom_match(app):                                # noqa: F811
    app.chosen.update({
        "Difficulty": "challenging", "Opponent": "Captain Volt",
        "Moves": "advanced", "Rounds": "5", "Seconds in a round": "30",
        "Knockdowns": "off", "Tied matches": "stay a tie"})
    assert app.custom_rules() == Rules(
        "challenging", 3, True, 5, 30.0, extra=False, knockdowns=False)


def test_practice_of_getting_up(app):                          # noqa: F811
    app.actions()["Getting up"]()
    for _ in range(2):
        press(app, pygame.K_SPACE)
        assert app.game.state == COUNT
        while not app.game.bell:
            run_for(app, 0.05)
        press(app, pygame.K_SPACE)
        run_for(app, 1)
        assert app.spoken[-1].startswith("You are up!")
