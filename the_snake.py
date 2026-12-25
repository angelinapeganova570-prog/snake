import pygame
import random

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

class GameObject:
    """Базовый класс для игровых объектов.

    Содержит общие атрибуты (позиция и цвет) и абстрактный метод отрисовки,
    который переопределяется в дочерних классах.
    """

    def __init__(self):
        """Инициализирует базовые атрибуты объекта: позицию в центре экрана."""
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body_color = None

    def draw(self, surface):
        """Абстрактный метод отрисовки объекта на поверхности.

        Переопределяется в дочерних классах.
        """
        pass

class Apple(GameObject):
    """Класс яблока, наследуется от GameObject.

    Яблоко отображается красным квадратом размером с одну ячейку
    в случайной позиции игрового поля.
    """

    def __init__(self):
        """Задаёт цвет яблока и устанавливает начальную случайную позицию."""
        super().__init__()
        self.body_color = APPLE_COLOR
        self.randomize_position()

    def randomize_position(self):
        """Устанавливает случайное положение яблока на игровом поле.

        Координаты выбираются кратными размеру ячейки, чтобы яблоко
        оказалось ровно в пределах одной клетки.
        """
        self.position = (
            random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
            random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE,
        )

    def draw(self, surface):
        """Отрисовывает яблоко на игровой поверхности."""
        pygame.draw.rect(
            surface,
            self.body_color,
            (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE),
        )
        pygame.draw.rect(
            surface,
            BORDER_COLOR,
            (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE),
            1,
        )

class Snake(GameObject):
    """Класс змейки, наследуется от GameObject.

    Змейка представлена списком координат сегментов. Управляет движением,
    отрисовкой, обработкой направления и сбросом состояния.
    """

    def __init__(self):
        """Инициализирует начальное состояние змейки."""
        super().__init__()
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = RIGHT
        self.next_direction = None
        self.body_color = SNAKE_COLOR

    def update_direction(self):
        """Обновляет направление движения змейки на следующее (если задано)."""
        if self.next_direction is not None:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Обновляет позицию змейки.

        Добавляет новую голову в начало списка позиций и удаляет последний
        элемент (хвост), если длина змейки не увеличилась.
        """
        head_x, head_y = self.positions[0]
        dx, dy = self.direction
        new_head = (
            head_x + dx * GRID_SIZE,
            head_y + dy * GRID_SIZE,
        )
        self.positions.insert(0, new_head)
        if len(self.positions) > self.length:
            self.positions.pop()

    def draw(self, surface):
        """Отрисовывает змейку на экране.

        Каждый сегмент рисуется как квадрат размером с ячейку с рамкой.
        """
        for position in self.positions:
            pygame.draw.rect(
                surface,
                self.body_color,
                (position[0], position[1], GRID_SIZE, GRID_SIZE),
            )
            pygame.draw.rect(
                surface,
                BORDER_COLOR,
                (position[0], position[1], GRID_SIZE, GRID_SIZE),
                1,
            )


def get_head_position(self):
        """Возвращает позицию головы змейки (первый элемент списка positions)."""
        return self.positions[0]

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = RIGHT
        self.next_direction = None

def handle_keys(snake):
    """Обрабатывает нажатия клавиш для изменения направления змейки.

    Также обрабатывает событие закрытия окна.
    Направление не может быть изменено на противоположное текущему.
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake.direction != DOWN:
                snake.next_direction = UP
            elif event.key == pygame.K_DOWN and snake.direction != UP:
                snake.next_direction = DOWN
            elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                snake.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                snake.next_direction = RIGHT

def main():
    """Основная функция игры.

    Инициализирует Pygame, создаёт игровое окно, объекты змейки и яблока,
    и запускает бесконечный игровой цикл.
    """
    pygame.init()

    # Настройка игрового окна:
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

    # Заголовок окна игрового поля:
    pygame.display.set_caption('Змейка')

    # Настройка времени:
    clock = pygame.time.Clock()

    snake = Snake()
    apple = Apple()

    while True:
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        # Проверка: съела ли змейка яблоко
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position()

        # Проверка столкновения змейки с самой собой
        head = snake.get_head_position()
        if head in snake.positions[1:]:
            snake.reset()
            apple.randomize_position()

        # Проверка выхода за границы игрового поля
        if (head[0] < 0 or head[0] >= SCREEN_WIDTH or
                head[1] < 0 or head[1] >= SCREEN_HEIGHT):
            snake.reset()
            apple.randomize_position()

        # Отрисовка: очищаем экран, рисуем яблоко и змейку
        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw(screen)
        snake.draw(screen)
        pygame.display.update()
        clock.tick(SPEED)

if __name__ == "__main__":
    main()
