import tkinter as tk
import pygame
import pygame._sdl2
import random

import os

cdef extern from "SDL.h" nogil:
    # [...]
    SDL_Window * SDL_CreateWindowFrom(const void *data)


cdef class Window:
    # [...]
    
    @classmethod
    def from_foreign_window(cls, other):
        cdef Window self = cls.__new__(cls)
        os.environ['SDL_HINT_VIDEO_WINDOW_SHARE_PIXEL_FORMAT'] = str(hex(other))
        cdef long long data = other
        cdef void* data_ptr = <void*>data
        cdef SDL_Window* window = SDL_CreateWindowFrom(data_ptr)
        self._win = window
        self._is_borrowed = 0
        SDL_SetWindowData(window, "pg_window", <PyObject*>self)
        return self

root = tk.Tk()
button_win = tk.Frame(root, width = 500, height = 25)
button_win.pack(side = tk.TOP)
embed_pygame = tk.Frame(root, width = 500, height = 500)
embed_pygame.pack(side = tk.TOP)

pygame.display.init()
win = pygame._sdl2.Window.from_foreign_window(embed_pygame.winfo_id())
renderer = pygame._sdl2.Renderer(win)

def random_color():
    global rect_color
    rect_color = pygame.Color(0)
    rect_color.hsla = (random.randrange(360), 100, 50, 100)
random_color() 
color_button = tk.Button(button_win, text = 'random color',  command = random_color)
color_button.pack(side=tk.LEFT)

def update():
    renderer.draw_color = (255, 255, 255, 255)
    renderer.clear()
    renderer.draw_color = rect_color
    renderer.fill_rect((150, 150, 200, 200))
    renderer.present()
    root.update()  
    root.after(100, update)

update()
tk.mainloop()