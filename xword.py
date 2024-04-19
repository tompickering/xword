#!/usr/bin/env python3

import os
import time

import sdl2.ext
import sdl2.sdlgfx
import sdl2.sdlttf

SQSZ = 40
BORDER = 2
SQSZ_INNER = SQSZ - 2*BORDER

class XWord(object):

    def __init__(self, w, h):
        self.w = w
        self.h = h

        self.letters = []
        for j in range(h):
            self.letters.append([b'A'] * w)

        self.init_window()
        self.init_chars()

    def init_window(self):
        sdl2.ext.init()
        sdl2.sdlttf.TTF_Init()

        self.window = sdl2.ext.Window('XWord', size=(self.w*SQSZ, self.h*SQSZ))
        self.window.show()
        self.renderer = sdl2.ext.Renderer(self.window)

    def init_chars(self):
        font = sdl2.sdlttf.TTF_OpenFont(b'/usr/share/fonts/truetype/freefont/FreeSans.ttf', 30)
        self.chars = {}
        for c in range(ord('A'), ord('Z') + 1):
            ch = chr(c).encode()
            surf = sdl2.sdlttf.TTF_RenderText_Solid(font, ch, sdl2.SDL_Color(0, 0, 0))
            self.chars[ch] = sdl2.SDL_CreateTextureFromSurface(self.renderer.renderer, surf)

    def render(self):
        self.renderer.clear(0)

        for j in range(self.h):
            for i in range(self.w):
                x = i*SQSZ+BORDER
                y = j*SQSZ+BORDER
                sdl2.sdlgfx.boxRGBA(
                    self.renderer.renderer,
                    x, y, x + SQSZ_INNER, y + SQSZ_INNER,
                    255, 255, 255, 255)
                sdl2.SDL_RenderCopy(
                    self.renderer.renderer,
                    self.chars[self[i, j]],
                    None,
                    sdl2.SDL_Rect(x, y, SQSZ_INNER, SQSZ_INNER))

        self.renderer.present()

    def __getitem__(self, pos):
        return self.letters[pos[0]][pos[1]]

    def run(self):
        self.running = True

        while self.running:
            self.render()
            time.sleep(1/30)

if __name__ == '__main__':
    XWord(15, 15).run()
