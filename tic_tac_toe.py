import pygame
import tkinter as tk
from tkinter import messagebox

SCREEN_HEIGHT = 650
SCREEN_WIDTH = 650
def ask_symbol():
    """Shows a Tkinter window and asks the player to choose X or O."""
    choice = {"symbol": None}  # dictionary so nested function can modify it

    def set_choice(symbol):
        choice["symbol"] = symbol
        root.destroy()

    root = tk.Tk()
    root.title("Choose Symbol")
    root.geometry("250x150")

    label = tk.Label(root, text="Choose your symbol:", font=("Arial", 12))
    label.pack(pady=10)

    btn_x = tk.Button(root, text="Play as X", font=("Arial", 12), command=lambda: set_choice("X"))
    btn_x.pack(pady=5)

    btn_o = tk.Button(root, text="Play as O", font=("Arial", 12), command=lambda: set_choice("O"))
    btn_o.pack(pady=5)

    root.mainloop() 
    return choice["symbol"]

pygame.init()
screen = pygame.display.set_mode((SCREEN_HEIGHT,SCREEN_WIDTH))
screen.fill("WHITE")
pygame.draw.line(screen,"BLACK",(0,200),(650,200),3)
pygame.draw.line(screen,"BLACK",(0,425),(650,425),3)
pygame.draw.line(screen,"BLACK",(225,0),(225,650),3)
pygame.draw.line(screen,"BLACK",(435,0),(435,650),3)
running = True
loops = 0
click_x = 0
click_y = 0


user_clicked = False
user_choice_as_X_O = ask_symbol()
print(user_choice_as_X_O)
pygame.image.load("x_image.png")
areas_list = []

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            user_clicked = True
            click_x,click_y = event.pos
            loops+=1
            
        if user_clicked:
            if user_choice_as_X_O == "X":
                if click_x <= 216 and click_y <= 200:
                    pygame.draw.circle(screen, "RED",(100,100), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x >= 220 and click_x <= 432) and click_y <= 200:
                    pygame.draw.circle(screen, "RED",(322,100), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x > 432 and click_x <= 650) and click_y <= 200:
                    pygame.draw.circle(screen, "RED",(537,100), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x <= 216) and (click_y > 200 and click_y < 425):
                    pygame.draw.circle(screen, "RED",(104,315), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x > 216 and click_x <=432) and (click_y > 200 and click_y <= 425):
                    pygame.draw.circle(screen, "RED",(327,315), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x > 432 and click_x <=650) and (click_y > 200 and click_y <= 425):
                    pygame.draw.circle(screen, "RED",(536,312), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x <=216) and (click_y > 425 and click_y <= 650):
                    pygame.draw.circle(screen, "RED",(107,531), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x >= 220 and click_x <= 432) and (click_y > 425 and click_y <= 625):
                    pygame.draw.circle(screen, "RED",(324,537), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
                elif (click_x > 432 and click_x <= 650) and (click_y > 425 and click_y <= 625):
                    pygame.draw.circle(screen, "RED",(536,533), 75)
                    user_clicked = False
                    user_choice_as_X_O = "O"
                    click_x = 0
                    click_y = 0
            elif user_choice_as_X_O == "O":
                if click_x <= 216 and click_y <= 200:
                    pygame.draw.circle(screen, "YELLOW",(100,100), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x >= 220 and click_x <= 432) and click_y <= 200:
                    pygame.draw.circle(screen, "YELLOW",(322,100), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x > 432 and click_x <= 650) and click_y <= 200:
                    pygame.draw.circle(screen, "YELLOW",(537,100), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x <= 216) and (click_y > 200 and click_y < 425):
                    pygame.draw.circle(screen, "YELLOW",(104,315), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x > 216 and click_x <=432) and (click_y > 200 and click_y <= 425):
                    pygame.draw.circle(screen, "YELLOW",(327,315), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x > 432 and click_x <=650) and (click_y > 200 and click_y <= 425):
                    pygame.draw.circle(screen, "YELLOW",(536,312), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x <=216) and (click_y > 425 and click_y <= 650):
                    pygame.draw.circle(screen, "YELLOW",(107,531), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x >= 220 and click_x <= 432) and (click_y > 425 and click_y <= 625):
                    pygame.draw.circle(screen, "YELLOW",(324,537), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0
                elif (click_x > 432 and click_x <= 650) and (click_y > 425 and click_y <= 625):
                    pygame.draw.circle(screen, "YELLOW",(536,533), 75)
                    user_clicked = False
                    user_choice_as_X_O = "X"
                    click_x = 0
                    click_y = 0

        
        
      
        
        
    pygame.display.update()
    if loops == 9:
            running = False
            option = messagebox.askquestion(message="Do You Want to restart the Game : ") 
            if option == "yes":
                loops = 0
            else:
                pygame.quit()



pygame.quit()


