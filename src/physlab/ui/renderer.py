from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Final, TypeAlias

Point: TypeAlias = tuple[float, float]

COLOUR_VELOCITY: Final[str] = "#2e7d32"  # green
COLOUR_ACCELERATION: Final[str] = "#1565c0"  # blue
COLOUR_NET_FORCE: Final[str] = "#c62828"  # red
COLOUR_FORCE: Final[str] = "#8d6e63"  # brown
COLOUR_BODY: Final[str] = "#3366cc"
COLOUR_TRAIL: Final[str] = "#9e9e9e"
COLOUR_GROUND: Final[str] = "#5d4037"
COLOUR_TEXT: Final[str] = "#000000"


class Renderer(ABC):
    @property
    @abstractmethod
    def size(self) -> tuple[int, int]:
        """Returns (width, height) in pixels, both ints."""

    @abstractmethod
    def clear(self) -> None:
        """Each subclass shall erase everything drawn so far."""

    @abstractmethod
    def draw_circle(self, center: Point, radius: float, fill: str) -> None:
        """Each subclass shall draw a circle filled with colour fill ("#rrggbb").

        No outline, centred at center, radius in pixels.
        """

    @abstractmethod
    def draw_line(
        self, start: Point, end: Point, colour: str, width: float = 1.0
    ) -> None:
        """Each subclass shall draw a straight line from start to end.

        Width in pixels.
        """

    @abstractmethod
    def draw_polyline(
        self, points: list[Point], colour: str, width: float = 1.0
    ) -> None:
        """Each subclass shall draw one connected line through all points, in order.

        With fewer than 2 points it shall draw nothing and not raise.
        """

    @abstractmethod
    def draw_arrow(
        self, start: Point, end: Point, colour: str, width: float = 2.0
    ) -> None:
        """Each subclass shall draw a line from start to end.

        It ends in an arrowhead at end.
        """

    @abstractmethod
    def draw_text(self, position: Point, text: str, colour: str) -> None:
        """Each subclass shall write text with its top left corner at position."""
