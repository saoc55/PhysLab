import tkinter as tk
from physlab.ui.tk import tk_renderer


window = tk.Tk()
canvas = tk.Canvas(window, width = 900, height = 600, bg = "#FFFFFF")
canvas.pack()
renderer = tk_renderer.TkRenderer(canvas)

renderer.draw_circle(center=(150, 200), radius=50.0, fill="#1565c0")
renderer.draw_line(start=(300, 100), end=(450, 300), colour="#2e7d32")
renderer.draw_polyline([(520, 150), (620, 250), (720, 150), (820, 250)], colour="#c62828")
renderer.draw_arrow(start=(150, 450), end=(450, 450), colour="#000000")
renderer.draw_text(position=(650, 450), text="hello world", colour="#000000")

renderer.draw_polyline([(200,200)], colour= "#c62828")
renderer.draw_polyline([], colour= "#c62828")
window.after(20000, renderer.clear)
window.mainloop()


