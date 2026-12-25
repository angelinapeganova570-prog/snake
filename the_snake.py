import pygame
import random
import sys

# Инициализация
pygame.init()

# Константы
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
FPS = 10

# Цвета
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()

# Шрифт
font = pygame.font.SysFont(None, 30)


def random_food(snake):
    """Генерирует случайную позицию для еды, не совпадающую со змейкой"""
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake:
            return (x, y)


def draw_text(text, x, y):
    surf = font.render(text, True, WHITE)
    screen.blit(surf, (x, y))


def game_over_screen(score):
    """Экран проигрыша"""
    screen.fill(BLACK)
    draw_text("ИГРА ОКОНЧЕНА", WIDTH // 2 - 100, HEIGHT // 2 - 60)
    draw_text(f"Ваш счёт: {score}", WIDTH // 2 - 80, HEIGHT // 2 - 20)
    draw_text("Нажмите R для рестарта", WIDTH // 2 - 140, HEIGHT // 2 + 20)
    draw_text("Нажмите Q для выхода", WIDTH // 2 - 130, HEIGHT // 2 + 60)
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True  # рестарт
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


def main():
    # Начальная змейка (3 сегмента)
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = (CELL_SIZE, 0)  # движение вправо
    food = random_food(snake)
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                    direction = (0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                    direction = (0, CELL_SIZE)
                elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                    direction = (-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                    direction = (CELL_SIZE, 0)

        # Новая позиция головы
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        # Проверка столкновения со стенами
        if (new_head[0] < 0 or new_head[0] >= WIDTH or
                new_head[1] < 0 or new_head[1] >= HEIGHT):
            if game_over_screen(score):
                main()
            return

        # Проверка столкновения с собой
        if new_head in snake:
            if game_over_screen(score):
                main()
            return

        # Вставка головы
        snake.insert(0, new_head)

        # Поедание еды
        if new_head == food:
            score += 1
            food = random_food(snake)
        else:
            # Убираем хвост, если не поели
            snake.pop()

        # Отрисовка
        screen.fill(BLACK)
        # Еда
        pygame.draw.rect(screen, RED, (*food, CELL_SIZE, CELL_SIZE))
        # Змейка
        for segment in snake:
            pygame.draw.rect(screen, GREEN, (*segment, CELL_SIZE, CELL_SIZE))
        # Счёт
        draw_text(f"Счёт: {score}", 10, 10)
        pygame.display.flip()

        clock.tick(FPS)


if __name__ == "__main__":
    main()
