"""Draws the ring. What all duels share is in arena.py."""
import pygame

from arena import Arena, two_figures
from duel import FULL
from game import COUNT
from panel import WHITE, YELLOW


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


def draw_icon(big: pygame.Surface) -> None:
    two_figures(big, (96, 30, 36))
    for y in (250, 340, 800):                # the ropes
        pygame.draw.line(big, WHITE, (130, y), (894, y), 18)
