import pygame
from random import randint

# Инициализация PyGame:
pygame.init()

# Константы
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)
SPEED = 8
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
pygame.display.set_caption('Змейка')
clock = pygame.time.Clock()


class GameObject:
    """Главный класс игры и ее отрисовки"""
    def __init__(self, position=None, body_color=(0, 0, 0)):
        if position is None:
            # Центрируем по сетке
            self.position = ((SCREEN_WIDTH // 2) // GRID_SIZE * GRID_SIZE, (SCREEN_HEIGHT // 2) // GRID_SIZE * GRID_SIZE)
        else:
            self.position = position
        self.body_color = body_color

    def draw(self, surface):
        pass


class Apple(GameObject):
    """Класс яблока наследует из главного класса игры"""
    def __init__(self, snake=None):
        super().__init__(body_color=APPLE_COLOR)
        self.randomize_position(snake)

    def randomize_position(self, snake=None):
        while True:
            self.position = (randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                             randint(0, GRID_HEIGHT - 1) * GRID_SIZE)
            if snake is None or self.position not in snake.positions:
                break
        return self.position

    def draw(self, surface):
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, self.body_color, rect)
        pygame.draw.rect(surface, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """Класс змеи наследует из главного класса игры"""
    def __init__(self):
        super().__init__(body_color=SNAKE_COLOR)
        self.reset()

    "Переход клетки"
    def update_direction(self):
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    "Делаем переход клетки"
    def move(self):
        self.update_direction()
        cur_x, cur_y = self.get_head_position()
        dx, dy = self.direction

        new_x = (cur_x + dx * GRID_SIZE) % SCREEN_WIDTH
        new_y = (cur_y + dy * GRID_SIZE) % SCREEN_HEIGHT
        new_pos = (new_x, new_y)

        # Проверка на столкновение
        if new_pos in self.positions[2:]:
            self.reset()
            return True

        self.positions.insert(0, new_pos)
        if len(self.positions) > self.length:
            self.last = self.positions.pop()
        else:
            self.last = None
        return False

    def draw(self, surface):
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(surface, BOARD_BACKGROUND_COLOR, last_rect)

        # Рисуем все сегменты
        for position in self.positions:
            rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(surface, self.body_color, rect)
            pygame.draw.rect(surface, BORDER_COLOR, rect, 1)

    "Само за себя говорит)"
    def get_head_position(self):
        return self.positions[0]
    "Снос к чертям"
    def reset(self):
        self.length = 1
        self.positions = [self.position]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None
        screen.fill(BOARD_BACKGROUND_COLOR)


def handle_keys(game_object):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    snake = Snake()
    apple = Apple(snake)

    while True:
        clock.tick(SPEED)
        handle_keys(snake)

        # Проверка врезалась ли в себя
        if snake.move():
            apple.randomize_position(snake)

        # Проверка поедания
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position(snake)

        apple.draw(screen)
        snake.draw(screen)
        pygame.display.update()


if __name__ == '__main__':
    main()