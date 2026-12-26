"""Draws the ring. What all duels share is in arena.py."""
import pygame

import classic
from arena import BLUE, Arena, two_figures
from duel import FULL
from game import COUNT
from panel import RED, WHITE, YELLOW


class Ring(Arena):
    CASE, TRIM = (96, 30, 36), (235, 190, 110)
    wide, high = 96, 60

    def draw(self, surface, game, names=("YOU", "RIVAL")) -> None:
        super().draw(surface, game, names)
        for who, x in ((0, 138), (1, 1022)):
            if game.rules.knockdowns:
                self.bar(surface, (x, 200, 24, 330),
                         round(game.balance[who] / FULL * 10), 10)
                self.text(surface, "BALANCE", (x + 12, 548), 14)
        if game.state == COUNT:
            box = pygame.Rect(0, 0, 420, 250)
            box.center = 600, 370
            pygame.draw.rect(surface, (10, 9, 12), box, border_radius=10)
            pygame.draw.rect(surface, YELLOW, box, 5, border_radius=10)
            self.text(surface, f"{names[game.down].upper()} DOWN",
                      (600, 280), 34)
            self.text(surface, str(game.count), (600, 365), 90, YELLOW)
            now = game.down == 0 and game.bell > 0
            self.text(surface, "SPACE: GET UP!" if now else
                      "Wait for the bell" if game.down == 0 else "",
                      (600, 455), 30, YELLOW if now else WHITE)

    # ---- the original of 1981 --------------------------------------------
    def original(self, surface, game, two=False) -> None:
        """Two lanes of nine rows, with the arms beside them."""
        def body(row, lane):
            return 520 + 160 * lane, 648 - 60 * row

        def arm(step, column):
            return 440 + 160 * column, 618 - 60 * step

        pygame.draw.rect(surface, WHITE, (395, 142, 410, 540), 4,
                         border_radius=8)
        for column in range(3):
            for step in range(classic.ROWS - 1):
                self.light(surface, arm(step, column), "off", RED, 7)
        for lane in range(classic.LANES):
            for row in range(classic.ROWS):
                self.light(surface, body(row, lane), "off")
        on = game.ticks // 12 % 2 == 0
        for me, color, shape in zip(game.boxers, (RED, BLUE),
                                    ("dot", "square")):
            at = me.row if me.who == 0 else me.row - 1
            for step in range(me.arm):
                self.light(surface, arm(at + step * me.ahead,
                                        me.punch_column), "square", YELLOW,
                           12)
            if me.blocking:
                self.light(surface, arm(at, me.block_column), "square",
                           WHITE, 14)
            if on or not (me.stagger or game.down == me.who):
                self.light(surface, body(me.row, me.lane), shape, color, 24)
        count = game.state == classic.COUNT
        self.text(surface, "COUNT" if count else "ROUND", (225, 250), 26)
        self.text(surface, str(game.number if count else game.round),
                  (225, 310), 64, YELLOW)
        self.text(surface, f"{int(game.clock + 0.99)} SECONDS", (225, 400),
                  26)
        if not two:
            self.text(surface, f"LEVEL {game.level}", (225, 450), 26)
        names = ("PLAYER 1", "PLAYER 2") if two else ("YOU", "COMPUTER")
        for who, y in ((1, 210), (0, 470)):
            self.text(surface, names[who], (975, y), 26)
            self.text(surface, f"{game.round_score(who):g}", (975, y + 55),
                      54, YELLOW)
            self.text(surface, f"ROUNDS WON: {game.won[who]}", (975, y + 110),
                      22)


def draw_icon(big: pygame.Surface) -> None:
    two_figures(big, (96, 30, 36))
    for y in (250, 340, 800):                # the ropes
        pygame.draw.line(big, WHITE, (130, y), (894, y), 18)
