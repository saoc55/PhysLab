from __future__ import annotations
import tkinter as tk
from physlab.ui.renderer import Point, Renderer

class TkRenderer(Renderer):
    def __init__(self, canvas) -> None:
        self._canvas = canvas

    @property
    def size(self) -> tuple[int, int]:
        """Returns (width, height) in pixels, both ints."""
        width = self._canvas.cget("width")
        height = self._canvas.cget("height")
        return (int(width), int(height))

    def clear(self):
        """Each subclass shall eraseeverything drawn so far."""
        self._canvas.delete("all")

    def draw_circle(self, center: Point, radius: float, fill: str):
        """Each subclass shall draw a circlefilled with colour fill ("#rrggbb"),with no outline, centred atcenter, radius in pixels"""
        cx, cy = center
        top_left_corner = (cx - radius, cy - radius)
        bottom_right_corner = (cx + radius, cy + radius)

        x0, y0 = top_left_corner
        x1, y1 = bottom_right_corner

        self._canvas.create_oval(x0, y0, x1, y1, fill= fill, outline= "")
        
    def draw_line(self, start: Point, end: Point, colour: str, width: float = 1.0):
        """Each subclass shall draw astraight line from start to end,width in pixels."""
        x1, y1 = start
        x2, y2 = end
        self._canvas.create_line(x1, y1, x2, y2, fill = colour, width = width)

    def draw_polyline(self, points: list[Point], colour: str, width: float = 1.0):
        """Each subclass shall draw oneconnected line through all points,in order. With fewer than 2 pointsit shall draw nothing and notraise"""
        if len(points) < 2:
            return

        flat_coords = [coord for p in points for coord in p]
        self._canvas.create_line(*flat_coords, fill = colour, width = width)

    def draw_arrow(self, start: Point, end: Point, colour: str, width: float = 2.0):
        """Each subclass shall draw a linefrom start to end with anarrowhead at end."""
        x1, y1 = start
        x2, y2 = end
        self._canvas.create_line(x1, y1, x2, y2, fill=colour, width=width, arrow=tk.LAST)

    def draw_text(self, position: Point, text: str, colour: str):
        """Each subclass shall write textwith its top left corner atposition."""
        x, y = position
        self._canvas.create_text(x, y, text= text, fill= colour, anchor=tk.NW, font=("Courier", 10))