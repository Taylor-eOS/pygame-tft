import pygame
import sys

SCREEN_W = 320
SCREEN_H = 240

pygame.init()
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 16)

class Icon:
    def __init__(self, x, y, label, color):
        self.rect = pygame.Rect(x, y, 48, 48)
        self.label = label
        self.color = color
    def draw(self, surf, selected):
        pygame.draw.rect(surf, self.color, self.rect)
        if selected:
            pygame.draw.rect(surf, (255,255,0), self.rect, 2)
        text = font.render(self.label, True, (0,0,0))
        surf.blit(text, (self.rect.x + 4, self.rect.y + 52))
    def hit(self, pos):
        return self.rect.collidepoint(pos)

class Window:
    def __init__(self, title, content):
        self.rect = pygame.Rect(40, 40, 200, 120)
        self.title = title
        self.content = content
        self.dragging = False
    def draw(self, surf):
        pygame.draw.rect(surf, (220,220,220), self.rect)
        pygame.draw.rect(surf, (0,0,0), self.rect, 2)
        bar = pygame.Rect(self.rect.x, self.rect.y, self.rect.w, 20)
        pygame.draw.rect(surf, (50,50,200), bar)
        title = font.render(self.title, True, (255,255,255))
        surf.blit(title, (bar.x + 4, bar.y + 3))
        close = pygame.Rect(bar.right - 20, bar.y, 20, 20)
        pygame.draw.rect(surf, (200,50,50), close)
        surf.blit(font.render("X", True, (255,255,255)), (close.x + 6, close.y + 3))
        y = self.rect.y + 30
        for line in self.content:
            surf.blit(font.render(line, True, (0,0,0)), (self.rect.x + 6, y))
            y += 16
    def titlebar_hit(self, pos):
        return pygame.Rect(self.rect.x, self.rect.y, self.rect.w, 20).collidepoint(pos)
    def close_hit(self, pos):
        return pygame.Rect(self.rect.right - 20, self.rect.y, 20, 20).collidepoint(pos)
    def move(self, dx, dy):
        self.rect.x += dx
        self.rect.y += dy

icons = [
    Icon(20, 20, "Books", (120,200,120)),
    Icon(100, 20, "Notes", (120,180,220)),
    Icon(180, 20, "About", (200,160,120))
]

windows = []
selected_icon = None
drag_offset = (0,0)

def open_window(label):
    if label == "Books":
        return Window("Books", ["Book A","Book B","Book C"])
    if label == "Notes":
        return Window("Notes", ["Todo:","- Build reader","- Drink tea"])
    return Window("About", ["Touch UI Demo","320x240 layout","Mouse = finger"])

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            for w in reversed(windows):
                if w.close_hit(pos):
                    windows.remove(w)
                    break
                if w.titlebar_hit(pos):
                    w.dragging = True
                    drag_offset = (pos[0] - w.rect.x, pos[1] - w.rect.y)
                    break
            else:
                selected_icon = None
                for icon in icons:
                    if icon.hit(pos):
                        selected_icon = icon
                        windows.append(open_window(icon.label))
                        break

        if event.type == pygame.MOUSEBUTTONUP:
            for w in windows:
                w.dragging = False

        if event.type == pygame.MOUSEMOTION:
            for w in windows:
                if w.dragging:
                    w.rect.x = event.pos[0] - drag_offset[0]
                    w.rect.y = event.pos[1] - drag_offset[1]

    screen.fill((30,120,180))

    for icon in icons:
        icon.draw(screen, icon == selected_icon)

    for w in windows:
        w.draw(screen)

    pygame.display.flip()
    clock.tick(60)
