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


center = (4, 2)
snake = Snake((1, 0), [
    (center[0], center[1]),
    (center[0] - 1, center[1]),
    (center[0] - 2, center[1])
])
snake.setter((-1, 0))
print(snake.__direction__)