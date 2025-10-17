import random
import pygame
import string

screen = pygame.display.set_mode((600, 800), pygame.DOUBLEBUF)
pygame.display.set_caption("Wordle But Jankier")

# Format word file
words = open("sgb-words.txt", "r")
words = words.readlines()
for word in words:
    words[words.index(word)] = word[:5]

theword = random.choice(words)
thewordlist = list(theword)
print(f"Wordle! Guess a word.")
print(theword)
pygame.font.init()
my_font = pygame.font.SysFont('Copperplate', 50)

place = 0
attempt = 0
current = []
currentstr = ""
pastwords = []

letters = string.ascii_lowercase

message = "Not a word."
messagetime = 0


def endGame(cond):
    global message, messagetime
    if cond == 'win':
        message = 'you win!'
        messagetime = 100000000000
    elif cond == 'out':
        message = 'Better luck next time'
        messagetime = 1000000000000

def keyType(key):
    global place, attempt, current, currentstr, message, messagetime
    if key == 'backspace':
        if current:
            current.pop()
            place -= 1
            currentstr = currentstr[:len(currentstr)-1]
    elif key == 'return':
        if len(current) == 5 and currentstr in words:

            # add the word to pastwords, along with the attempt number
            for i in current:
                loc = list(currentstr).index(i[0])
                if i[0] in thewordlist and loc == thewordlist.index(i[0]):
                    current[current.index(i)].append((0,255,0))
                elif i[0] in thewordlist:
                    current[current.index(i)].append((255, 255, 0))
                else:
                    current[current.index(i)].append((80, 80, 80))
            pastwords.append([attempt, current, currentstr])
            current = []
            currentstr = ''
            attempt += 1
            place = 0
        elif len(current) == 5:
            message, messagetime = 'Invalid word', 1000
        else: message, messagetime = 'Not enough letters', 1000
    else:
        key = pygame.key.get_pressed()
        for i in letters:
            if key[pygame.key.key_code(i)]:
                key = i
                break
        if key != pygame.key.get_pressed():
            if place < 5:
                for thing in pastwords:
                    if thing[0] == key and thing[2] == (80, 80, 80):
                        message = 'not valid'
                        messagetime = 500
                        break
                current.append([key, place])
                currentstr += key
                place += 1




def drawWords():
    pygame.draw.rect(screen, (200, 200, 200), (0, 0, 600, 800))
    text_surface = my_font.render('Wordle But Jankier', False, (0, 0, 0))
    screen.blit(text_surface, (37, 0))
    for x in range(5):
        for y in range(6):
            pygame.draw.rect(screen, (150, 150, 150), (50+100*x, 55+100*y, 80, 80))
            pygame.draw.rect(screen, (20, 20, 20), (55 + 100 * x, 60 + 100 * y, 70, 70))

    for val in current:
        # draw rectangle
        pygame.draw.rect(screen, (100, 100, 100), (50 + 100 * val[1], 55 + 100 * attempt, 80, 80))
        pygame.draw.rect(screen, (40, 40, 40), (55 + 100 * val[1], 60 + 100 * attempt, 70, 70))

        # Draw letter
        text_surface = my_font.render(val[0], False, (255, 255, 255))
        screen.blit(text_surface, (55 + (70-text_surface.get_width())/2 + 100 * val[1],
                                   60 + (70-text_surface.get_height())/2 + 100 * attempt,
                                   70, 70))
    for pastword in pastwords:
        att = pastword[0]
        prev = []
        for val in pastword[1]:
            # draw rectangle

            pygame.draw.rect(screen, (100, 100, 100), (50 + 100 * val[1], 55 + 100 * att, 80, 80))
            pygame.draw.rect(screen, (40, 40, 40), (55 + 100 * val[1], 60 + 100 * att, 70, 70))

            # Draw letter
            letter = my_font.render(val[0], False, val[2])
            screen.blit(letter, (55 + (70 - letter.get_width()) / 2 + 100 * val[1],
                                       60 + (70 - letter.get_height()) / 2 + 100 * att,
                                       70, 70))

running = True
while running:
    drawWords()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE and messagetime < 10000:
                keyType('backspace')
            elif event.key == pygame.K_RETURN and messagetime < 10000:
                if currentstr == theword:
                    endGame('win')
                keyType('return')

            elif messagetime < 10000:
                keyType(event.key)


    if message and messagetime:
        messagetime -= 1
        msg = my_font.render(message, False, (255, 255, 255))
        pygame.draw.rect(screen, (100, 100, 100), ((600-msg.get_width())/2-20, 670, msg.get_width()+40, 60))
        screen.blit(msg, (300-msg.get_width()/2, 670))

    if attempt == 6 and message != 'you win!':
        endGame('out')


    pygame.display.flip()
pygame.quit()
