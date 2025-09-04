import pygame
import sys


pygame.init()


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (120, 124, 126)
GREEN = (83, 141, 78)
YELLOW = (181, 159, 59)


WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mi Wordle - Pygame Edition")


background = pygame.image.load("img/imagen_fondo.jpg")  
background = pygame.transform.scale(background, (WIDTH, HEIGHT))


FONT = pygame.font.SysFont("arial", 40)
BIG_FONT = pygame.font.SysFont("arial", 60)


word = "TRINEO"
WORD_LEN = len(word)
MAX_TRIES = 6


board = [["" for _ in range(WORD_LEN)] for _ in range(MAX_TRIES)]
colors = [[GRAY for _ in range(WORD_LEN)] for _ in range(MAX_TRIES)]

current_row = 0
current_col = 0
game_over = False
message = ""


def draw_board():
    screen.blit(background, (0, 0))

    for row in range(MAX_TRIES):
        for col in range(WORD_LEN):
            rect = pygame.Rect(50 + col * 70, 50 + row * 70, 60, 60)
            pygame.draw.rect(screen, colors[row][col], rect, border_radius=5)
            pygame.draw.rect(screen, BLACK, rect, 2, border_radius=5)

            if board[row][col] != "":
                letter = FONT.render(board[row][col], True, BLACK)
                screen.blit(letter, (rect.x + 15, rect.y + 10))

    
    if game_over:
        text = BIG_FONT.render(message, True, BLACK)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 500))

    pygame.display.flip()


def check_guess(guess, row):
    global game_over, message
    guess = guess.upper()
    word_letters = list(word)

    for i in range(WORD_LEN):
        if guess[i] == word[i]:
            colors[row][i] = GREEN
            word_letters[i] = None
        elif guess[i] in word_letters:
            colors[row][i] = YELLOW
            word_letters[word_letters.index(guess[i])] = None
        else:
            colors[row][i] = GRAY

    if guess == word:
        game_over = True
        message = "¡Ganaste!"
    elif row == MAX_TRIES - 1:
        game_over = True
        message = f"Perdiste! ({word})"



running = True
while running:
    draw_board()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()

        if not game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE and current_col > 0:
                    current_col -= 1
                    board[current_row][current_col] = ""

                elif event.key == pygame.K_RETURN and current_col == WORD_LEN:
                    guess = "".join(board[current_row])
                    check_guess(guess, current_row)
                    current_row += 1
                    current_col = 0

                elif event.unicode.isalpha() and current_col < WORD_LEN:
                    board[current_row][current_col] = event.unicode.upper()
                    current_col += 1
