import pygame
import random


class Snake:
    def __init__(self, direction: tuple[int, int], snake: list[tuple[int, int]]):
        self.__direction__ = direction
        self.__snake__ = snake

    def move(self):
        self.__snake__.pop()
        self.__snake__.insert(0, (self.__snake__[0][0] + self.__direction__[0], self.__snake__[0][1] + self.__direction__[1]))

    def expand(self):
        self.__snake__.append(self.__snake__[-1])

    def check_collision(self):
        for i in range(1, len(self.__snake__)):
            if self.__snake__[0] == self.__snake__[i]:
                return True
        return False

    def getter(self):
        return self.__snake__

    def setter(self, dir: tuple[int, int]):  # Добавить логику запрета на изменения направления движения в случае когда этого делать нельзя
        if self.__direction__[0] == dir[0] and self.__direction__[1] != dir[1]:
            return
        if self.__direction__[0] != dir[0] and self.__direction__[1] == dir[1]:
            return
        self.__direction__ = dir




class Apple:
    def __init__(self, x, y):
        self.__x__ = x
        self.__y__ = y

    def getter(self):
        return (self.__x__, self.__y__)

    def setter(self, x, y):
        self.__x__ = x
        self.__y__ = y

"""
class Game:
a) Размеры поля, коодинаты всей змейки, координаты яблока, полe, счет
б) run, добавить счет, педеспавнить яблоко(если проверка столкновения с яблоком), проверкa столкновения с яблоком    
"""


class Game:
    def __init__(self, width: int, height: int, cell: int):
        self.__cell__ = cell
        self.__width__ = width
        self.__height__ = height
        self.__score__ = 0
        self.__win_score__ = 30


        self.__cols__ = self.__width__ // self.__cell__
        self.__rows__ = self.__height__ // self.__cell__
        center = (self.__cols__ // 2, self.__rows__ // 2)

        self.__bg_color__ = (38,232,88)
        self.__snake_color__= (241,19,19)

        pygame.init()
        self.__screen__ = pygame.display.set_mode((self.__width__, self.__height__))
        pygame.display.set_caption("Змея в погоне за яблоками")
        self.__clock__ = pygame.time.Clock()

        self.__snake__ = Snake((0,1), [(center[0] - i, center[1]) for i in range(3)])
        self.__apple__ = Apple(random.randint(0, self.__cols__ - 1), random.randint(0, self.__rows__ - 1))

        self.__apple_img__ = pygame.image.load("apple.webp").convert_alpha()
        self.__apple_img__ = pygame.transform.scale(self.__apple_img__, (self.__cell__, self.__cell__))

        self.__snake_img__ = pygame.image.load("snake.jpg").convert_alpha()
        self.__snake_img__ = pygame.transform.scale(self.__snake_img__, (self.__cell__, self.__cell__))

        #Дозаменить
        self.__snake_head_img__ = pygame.image.load("head_1.png").convert_alpha()
        self.__snake_head_img__ = pygame.transform.scale(self.__snake_head_img__, (self.__cell__, self.__cell__))

        self.__font__ = pygame.font.get_fonts()[18]
        self.__font__ = pygame.font.SysFont(self.__font__, 36)


    def check_apple(self):
        if self.__snake__.getter()[0] == self.__apple__.getter():
            return True
        return False

    def change_apple(self):
        if self.check_apple():
            self.respawn()
            self.__score__ += 1

    def respawn(self):
        cols = [i for i in range(self.__cols__)]
        rows = [i for i in range(self.__rows__)]
        if self.check_apple():
            self.__apple__.setter(random.choice(cols), random.choice(rows))




    # 1) Взятие данных от игрока
    # 2) Логика работы игры
    # 3) Отрисовка всего
    def run(self):
        isRun = True
        while isRun:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    isRun = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w:
                        self.__snake__.setter((0, -1))
                    if event.key == pygame.K_s:
                        self.__snake__.setter((0, 1))
                    if event.key == pygame.K_a:
                        self.__snake__.setter((-1, 0))  # от первой вычесть, вторую не менять
                    if event.key == pygame.K_d:
                        self.__snake__.setter((1, 0))
            self.__screen__.fill(self.__bg_color__)

            score_text = self.__font__.render(f"Счет: {self.__score__}", True, (0, 0, 0))
            self.__screen__.blit(
                score_text,
                (self.__width__ - score_text.get_width() - 20, 20)
            )
            self.__snake__.move()

            if self.__snake__.check_collision():
                isRun = False

            head_x, head_y = self.__snake__.getter()[0]
            if self.check():
                isRun = False

            self.__screen__.blit(self.__snake_head_img__, (head_x * self.__cell__, head_y * self.__cell__))
            for (x, y) in self.__snake__.getter()[1:]:
                self.__screen__.blit(self.__snake_img__, (x * self.__cell__, y * self.__cell__))

            apple_x, apple_y = self.__apple__.getter()
            self.__screen__.blit(self.__apple_img__, (apple_x * self.__cell__, apple_y * self.__cell__))

            if self.check_apple():
                self.__snake__.expand()
                self.change_apple()

            if self.__score__ == self.__win_score__:
                isRun = False

            pygame.display.flip()
            self.__clock__.tick(10)

    def check(self):
        head_x, head_y = self.__snake__.getter()[0]
        if head_x < 0 or head_x >= self.__cols__:
            return True
        if head_y < 0 or head_y >= self.__rows__:
            return True
        return False


def main():
    g = Game(1000, 800, 50)
    g.run()


if __name__ == "__main__":
    main()
