from __future__ import annotations

import tkinter as tk

from physlab.ui.renderer import Point, Renderer


class TkRenderer(Renderer):
    """A renderer that draws on a tkinter canvas"""

    def __init__(self, canvas: tk.Canvas) -> None:
        self._canvas = canvas

    @property
    def size(self) -> tuple[int, int]:
        """Returns (width, height) in pixels, both ints."""
        width = self._canvas.cget("width")
        height = self._canvas.cget("height")
        return (int(width), int(height))

    def clear(self) -> None:
        """Erases everything drawn so far."""
        self._canvas.delete("all")

    def draw_circle(self, center: Point, radius: float, fill: str) -> None:
        """Draws a circle filled with colour fill ("#rrggbb").

        No outline, centred at center, radius in pixels.
        """
        cx, cy = center
        x0, y0 = (cx - radius, cy - radius)
        x1, y1 = (cx + radius, cy + radius)

        self._canvas.create_oval(x0, y0, x1, y1, fill=fill, outline="")

    def draw_line(
        self, start: Point, end: Point, colour: str, width: float = 1.0
    ) -> None:
        """Draws a straight line from start to end, width in pixels."""
        x1, y1 = start
        x2, y2 = end
        self._canvas.create_line(x1, y1, x2, y2, fill=colour, width=width)

    def draw_polyline(
        self, points: list[Point], colour: str, width: float = 1.0
    ) -> None:
        """Draws one connected line through all points, in order.

        With fewer than 2 points it draws nothing and does not raise.
        """
        if len(points) < 2:
            return

        flat_coords = [coord for p in points for coord in p]
        self._canvas.create_line(*flat_coords, fill=colour, width=width)

    def draw_arrow(
        self, start: Point, end: Point, colour: str, width: float = 2.0
    ) -> None:
        """Draws a line from start to end with an arrowhead at end."""
        x1, y1 = start
        x2, y2 = end
        self._canvas.create_line(
            x1, y1, x2, y2, fill=colour, width=width, arrow=tk.LAST
        )

    def draw_text(self, position: Point, text: str, colour: str) -> None:
        """Writes text with its top left corner at position."""
        x, y = position
        self._canvas.create_text(
            x, y, text=text, fill=colour, anchor=tk.NW, font=("Courier", 10)
        )
