import pygame
import random
import math

# Инициализация Pygame
pygame.init()

# Цвета
DARK_BG = (10, 10, 20)
DARK_PANEL = (25, 25, 35)
GRID_COLOR = (50, 50, 70)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
BLUE = (0, 150, 255)
ORANGE = (255, 150, 0)
YELLOW = (255, 255, 0)
GREEN = (50, 255, 100)
PURPLE = (180, 70, 255)
RED = (255, 50, 50)
NEON_BLUE = (0, 200, 255)
NEON_GREEN = (0, 255, 150)
NEON_PINK = (255, 0, 150)
NEON_YELLOW = (255, 255, 100)
GOLD = (255, 215, 0)
SILVER = (192, 192, 192)
BRONZE = (205, 127, 50)

# Градиенты для блоков с улучшенными цветами
COLOR_GRADIENTS = {
    CYAN: [(0, 180, 180), (0, 230, 230), (120, 255, 255)],
    YELLOW: [(180, 180, 0), (230, 230, 0), (255, 255, 140)],
    PURPLE: [(120, 40, 180), (160, 60, 220), (200, 100, 255)],
    ORANGE: [(180, 80, 0), (230, 120, 0), (255, 160, 60)],
    BLUE: [(0, 50, 180), (0, 80, 220), (80, 130, 255)],
    GREEN: [(20, 160, 40), (40, 200, 80), (80, 255, 120)],
    RED: [(180, 20, 20), (220, 40, 40), (255, 80, 80)]
}

# Базовые размеры игрового поля
GRID_WIDTH = 10
GRID_HEIGHT = 20

# Доступные разрешения с увеличенными размерами блоков и оптимизированными шрифтами
RESOLUTIONS = [
    {
        "name": "800x600",
        "width": 800,
        "height": 600,
        "block_size": 28,  # Уменьшен с 32 для гарантии отображения всех рядов
        "button_width": 220,
        "button_height": 42,
        "title_font": 48,
        "menu_font": 22,
        "font": 16,
        "small_font": 12,
        "settings_font": 14,
        "settings_title_font": 18,
        "game_over_font": 28,
        "subtitle_font": 20
    },
    {
        "name": "1024x768",
        "width": 1024,
        "height": 768,
        "block_size": 32,  # Уменьшен с 36
        "button_width": 240,
        "button_height": 46,
        "title_font": 56,
        "menu_font": 24,
        "font": 18,
        "small_font": 14,
        "settings_font": 16,
        "settings_title_font": 20,
        "game_over_font": 32,
        "subtitle_font": 22
    },
    {
        "name": "1280x720",
        "width": 1280,
        "height": 720,
        "block_size": 36,  # Уменьшен с 40
        "button_width": 260,
        "button_height": 50,
        "title_font": 64,
        "menu_font": 26,
        "font": 20,
        "small_font": 15,
        "settings_font": 18,
        "settings_title_font": 22,
        "game_over_font": 36,
        "subtitle_font": 24
    },
    {
        "name": "1366x768",
        "width": 1366,
        "height": 768,
        "block_size": 38,  # Уменьшен с 42
        "button_width": 260,
        "button_height": 50,
        "title_font": 64,
        "menu_font": 26,
        "font": 20,
        "small_font": 15,
        "settings_font": 18,
        "settings_title_font": 22,
        "game_over_font": 36,
        "subtitle_font": 24
    },
    {
        "name": "1920x1080",
        "width": 1920,
        "height": 1080,
        "block_size": 44,  # Уменьшен с 48
        "button_width": 300,
        "button_height": 58,
        "title_font": 80,
        "menu_font": 30,
        "font": 22,
        "small_font": 16,
        "settings_font": 20,
        "settings_title_font": 24,
        "game_over_font": 44,
        "subtitle_font": 28
    }
]

# Фигуры тетриса
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[1, 1, 1], [0, 1, 0]],  # T
    [[1, 1, 1], [1, 0, 0]],  # L
    [[1, 1, 1], [0, 0, 1]],  # J
    [[0, 1, 1], [1, 1, 0]],  # S
    [[1, 1, 0], [0, 1, 1]]  # Z
]

COLORS = [CYAN, YELLOW, PURPLE, ORANGE, BLUE, GREEN, RED]


class AnimatedButton:
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=WHITE, font_size=32):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.is_hovered = False
        self.font = pygame.font.SysFont('arial', font_size, bold=True)
        self.animation_progress = 0
        self.pulse_direction = 1

    def draw(self, screen):
        # Анимация пульсации при наведении
        if self.is_hovered:
            self.animation_progress += 0.1 * self.pulse_direction
            if self.animation_progress >= 1.0:
                self.animation_progress = 1.0
                self.pulse_direction = -1
            elif self.animation_progress <= 0.0:
                self.animation_progress = 0.0
                self.pulse_direction = 1

            pulse_alpha = int(100 * self.animation_progress)
            pulse_color = self._adjust_color_brightness(self.hover_color, 20 + pulse_alpha)
        else:
            pulse_color = self.hover_color if self.is_hovered else self.color
            self.animation_progress = 0
            self.pulse_direction = 1

        # Рисуем кнопку с улучшенным дизайном
        border_radius = max(8, min(12, self.rect.height // 4))
        pygame.draw.rect(screen, pulse_color, self.rect, border_radius=border_radius)

        # Граница для кнопки
        pygame.draw.rect(screen, NEON_BLUE, self.rect, 2, border_radius=border_radius)

        # Текст
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def _adjust_color_brightness(self, color, amount):
        return tuple(max(0, min(255, c + amount)) for c in color)

    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered

    def is_clicked(self, pos, click):
        if self.rect.collidepoint(pos) and click:
            return True
        return False


class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.size = random.uniform(1.5, 4.0)
        self.speed_x = random.uniform(-1.5, 1.5)
        self.speed_y = random.uniform(-2.5, -0.5)
        self.life = 1.0

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.life -= 0.02
        self.size -= 0.05
        return self.life > 0 and self.size > 0

    def draw(self, screen):
        alpha = int(255 * self.life)
        size = max(1, int(self.size))
        color_with_alpha = (*self.color[:3], alpha)

        surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        pygame.draw.circle(surf, color_with_alpha, (size, size), size)
        screen.blit(surf, (self.x - size, self.y - size))


class Tetris:
    def __init__(self):
        # Настройки по умолчанию
        self.current_resolution = 2  # 1280x720
        self.pending_resolution = 2  # Ожидающее разрешение
        self.fullscreen = False
        self.pending_fullscreen = False  # Ожидающий режим экрана

        # Инициализация часов ДО применения настроек
        self.clock = pygame.time.Clock()

        # Частицы для эффектов
        self.particles = []
        self.grid_particles = []

        self.apply_settings()
        self.reset_game()

    def get_current_resolution_settings(self):
        """Возвращает настройки для текущего разрешения"""
        return RESOLUTIONS[self.current_resolution]

    def get_pending_resolution_settings(self):
        """Возвращает настройки для ожидающего разрешения"""
        return RESOLUTIONS[self.pending_resolution]

    def apply_settings(self):
        """Применяет текущие настройки разрешения и режима"""
        res_settings = self.get_current_resolution_settings()

        self.SCREEN_WIDTH = res_settings["width"]
        self.SCREEN_HEIGHT = res_settings["height"]
        self.BLOCK_SIZE = res_settings["block_size"]

        # Устанавливаем шрифты
        self.title_font = pygame.font.SysFont('arial', res_settings["title_font"], bold=True)
        self.menu_font = pygame.font.SysFont('arial', res_settings["menu_font"], bold=True)
        self.font = pygame.font.SysFont('arial', res_settings["font"])
        self.small_font = pygame.font.SysFont('arial', res_settings["small_font"])
        self.game_over_font = pygame.font.SysFont('arial', res_settings["game_over_font"], bold=True)
        self.subtitle_font = pygame.font.SysFont('arial', res_settings["subtitle_font"], bold=True)
        self.settings_font = pygame.font.SysFont('arial', res_settings["settings_font"])
        self.settings_title_font = pygame.font.SysFont('arial', res_settings["settings_title_font"], bold=True)

        if self.fullscreen:
            self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT), pygame.FULLSCREEN)
        else:
            self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))

        pygame.display.set_caption("Тетрис")

        # Пересчитываем размеры игровой области
        self.calculate_game_layout()

        # Пересоздаем кнопки
        self.create_menu_buttons()
        self.create_settings_buttons()

    def apply_pending_settings(self):
        """Применяет ожидающие настройки"""
        self.current_resolution = self.pending_resolution
        self.fullscreen = self.pending_fullscreen
        self.apply_settings()

    def calculate_game_layout(self):
        """Рассчитывает размеры игрового поля с максимальным использованием пространства"""
        res_settings = self.get_current_resolution_settings()

        # Базовый размер игрового поля
        self.GRID_AREA_WIDTH = GRID_WIDTH * self.BLOCK_SIZE
        self.GRID_AREA_HEIGHT = GRID_HEIGHT * self.BLOCK_SIZE

        # Адаптируем размер информационной панели для максимального использования пространства
        if self.SCREEN_WIDTH <= 800:
            self.INFO_PANEL_WIDTH = 200
            self.PANEL_SPACING = 20
            self.SIDE_MARGIN = 10
        elif self.SCREEN_WIDTH <= 1280:
            self.INFO_PANEL_WIDTH = 250
            self.PANEL_SPACING = 25
            self.SIDE_MARGIN = 15
        else:
            self.INFO_PANEL_WIDTH = 320
            self.PANEL_SPACING = 30
            self.SIDE_MARGIN = 20

        # Общая ширина игровой области (поле + панель)
        total_game_width = self.GRID_AREA_WIDTH + self.INFO_PANEL_WIDTH + self.PANEL_SPACING

        # Центрируем всю игровую область с минимальными отступами
        self.GAME_AREA_OFFSET_X = (self.SCREEN_WIDTH - total_game_width) // 2

        # Позиция игрового поля (слева) с учетом минимальных отступов
        self.GRID_OFFSET_X = max(self.SIDE_MARGIN, self.GAME_AREA_OFFSET_X)

        # Позиция информационной панели (справа от поля)
        self.INFO_PANEL_X = self.GRID_OFFSET_X + self.GRID_AREA_WIDTH + self.PANEL_SPACING

        # Вертикальное позиционирование - гарантируем, что всё поле видно
        available_height = self.SCREEN_HEIGHT - 40  # Оставляем отступ сверху и снизу

        if self.GRID_AREA_HEIGHT > available_height:
            # Если поле не помещается по высоте, размещаем его сверху с минимальным отступом
            self.GRID_OFFSET_Y = 20
            # Уменьшаем размер блоков для полного отображения
            if self.GRID_AREA_HEIGHT > self.SCREEN_HEIGHT - 20:
                # Для очень маленьких экранов дополнительно уменьшаем блоки
                scale_factor = (self.SCREEN_HEIGHT - 40) / self.GRID_AREA_HEIGHT
                self.BLOCK_SIZE = int(self.BLOCK_SIZE * scale_factor)
                self.GRID_AREA_WIDTH = GRID_WIDTH * self.BLOCK_SIZE
                self.GRID_AREA_HEIGHT = GRID_HEIGHT * self.BLOCK_SIZE
                self.GRID_OFFSET_Y = 20
        else:
            # Если поле помещается, центрируем его
            self.GRID_OFFSET_Y = max(20, (self.SCREEN_HEIGHT - self.GRID_AREA_HEIGHT) // 2)

        # Высота информационной панели - используем всю доступную высоту
        self.INFO_PANEL_HEIGHT = min(self.SCREEN_HEIGHT - 40, self.GRID_AREA_HEIGHT)

    def create_menu_buttons(self):
        """Создает кнопки для главного меню с адаптивным позиционированием"""
        res_settings = self.get_current_resolution_settings()
        button_width = res_settings["button_width"]
        button_height = res_settings["button_height"]
        center_x = self.SCREEN_WIDTH // 2 - button_width // 2

        # Адаптируем позиции кнопок в зависимости от разрешения
        if self.SCREEN_HEIGHT <= 600:
            buttons_start_y = self.SCREEN_HEIGHT // 2 - 30
        else:
            buttons_start_y = self.SCREEN_HEIGHT // 2 - 20

        self.start_button = AnimatedButton(
            center_x, buttons_start_y,
            button_width, button_height,
            "ИГРАТЬ",
            DARK_PANEL,
            NEON_GREEN,
            WHITE,
            res_settings["menu_font"]
        )

        self.settings_button = AnimatedButton(
            center_x, buttons_start_y + button_height + 15,
            button_width, button_height,
            "НАСТРОЙКИ",
            DARK_PANEL,
            NEON_BLUE,
            WHITE,
            res_settings["menu_font"]
        )

        self.quit_button = AnimatedButton(
            center_x, buttons_start_y + (button_height + 15) * 2,
            button_width, button_height,
            "ВЫХОД",
            DARK_PANEL,
            RED,
            WHITE,
            res_settings["menu_font"]
        )

    def create_settings_buttons(self):
        """Создает кнопки для меню настроек с оптимизированными размерами"""
        res_settings = self.get_current_resolution_settings()

        # Адаптируем размер кнопок в зависимости от разрешения
        if self.SCREEN_WIDTH <= 800:
            button_width = 200
            button_height = 36
            button_font = 12
            spacing = 6
        elif self.SCREEN_WIDTH <= 1280:
            button_width = 240
            button_height = 40
            button_font = 14
            spacing = 8
        else:
            button_width = 280
            button_height = 46
            button_font = 16
            spacing = 10

        center_x = self.SCREEN_WIDTH // 2 - button_width // 2

        self.resolution_buttons = []

        # Адаптируем стартовую позицию в зависимости от разрешения
        if self.SCREEN_HEIGHT <= 600:
            start_y = self.SCREEN_HEIGHT // 4 + 40
        else:
            start_y = self.SCREEN_HEIGHT // 4 + 50

        for i, res in enumerate(RESOLUTIONS):
            button = AnimatedButton(
                center_x, start_y + i * (button_height + spacing),
                button_width, button_height,
                res['name'],
                DARK_PANEL,
                NEON_GREEN if i == self.pending_resolution else NEON_BLUE,
                WHITE,
                button_font
            )
            self.resolution_buttons.append(button)

        mode_text = f"РЕЖИМ: {'ПОЛНЫЙ ЭКРАН' if self.pending_fullscreen else 'ОКОННЫЙ'}"
        self.mode_button = AnimatedButton(
            center_x, start_y + len(RESOLUTIONS) * (button_height + spacing),
            button_width, button_height,
            mode_text,
            DARK_PANEL,
            NEON_PINK,
            WHITE,
            button_font
        )

        self.apply_button = AnimatedButton(
            center_x, start_y + (len(RESOLUTIONS) + 1) * (button_height + spacing),
            button_width, button_height,
            "ПРИМЕНИТЬ",
            DARK_PANEL,
            NEON_GREEN,
            WHITE,
            button_font
        )

        self.back_button = AnimatedButton(
            center_x, start_y + (len(RESOLUTIONS) + 2) * (button_height + spacing),
            button_width, button_height,
            "НАЗАД",
            DARK_PANEL,
            RED,
            WHITE,
            button_font
        )

    def create_game_over_buttons(self):
        """Создает кнопки для экрана окончания игры"""
        res_settings = self.get_current_resolution_settings()

        if self.SCREEN_WIDTH <= 800:
            button_width = 200
            button_height = 40
            button_font = 18
        elif self.SCREEN_WIDTH <= 1280:
            button_width = 240
            button_height = 44
            button_font = 20
        else:
            button_width = 280
            button_height = 50
            button_font = 22

        center_x = self.SCREEN_WIDTH // 2 - button_width // 2

        if self.SCREEN_HEIGHT <= 600:
            menu_button_y = self.SCREEN_HEIGHT // 2 + 40
            restart_button_y = menu_button_y + button_height + 12
        else:
            menu_button_y = self.SCREEN_HEIGHT // 2 + 60
            restart_button_y = menu_button_y + button_height + 15

        restart_button = AnimatedButton(
            center_x, menu_button_y,
            button_width, button_height,
            "ИГРАТЬ СНОВА",
            DARK_PANEL,
            NEON_GREEN,
            WHITE,
            button_font
        )

        menu_button = AnimatedButton(
            center_x, restart_button_y,
            button_width, button_height,
            "ГЛАВНОЕ МЕНЮ",
            DARK_PANEL,
            NEON_BLUE,
            WHITE,
            button_font
        )

        return menu_button, restart_button

    def reset_game(self):
        """Сбрасывает состояние игры"""
        self.grid = []
        for _ in range(GRID_HEIGHT):
            self.grid.append([0] * GRID_WIDTH)

        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.game_over = False
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.fall_speed = 500
        self.last_fall_time = pygame.time.get_ticks()
        self.paused = False
        self.combo = 0
        self.last_clear_time = 0
        self.game_state = "menu"

    def new_piece(self):
        """Создает новую фигуру"""
        shape_idx = random.randint(0, len(SHAPES) - 1)
        shape = SHAPES[shape_idx]
        color = COLORS[shape_idx]
        x = GRID_WIDTH // 2 - len(shape[0]) // 2
        y = 0
        return {'shape': shape, 'x': x, 'y': y, 'color': color}

    def valid_move(self, piece, x, y):
        """Проверяет, является ли перемещение допустимым"""
        try:
            for i, row in enumerate(piece['shape']):
                for j, cell in enumerate(row):
                    if cell:
                        # Проверяем выход за границы сетки
                        if x + j < 0 or x + j >= GRID_WIDTH or y + i >= GRID_HEIGHT:
                            return False
                        # Проверяем столкновение с другими блоками (только если текущая позиция внутри сетки)
                        if y + i >= 0 and self.grid[y + i][x + j]:
                            return False
            return True
        except Exception as e:
            return False

    def rotate_piece(self, piece):
        """Поворачивает фигуру"""
        try:
            rotated = []
            for j in range(len(piece['shape'][0])):
                new_row = []
                for i in range(len(piece['shape']) - 1, -1, -1):
                    new_row.append(piece['shape'][i][j])
                rotated.append(new_row)

            old_shape = piece['shape']
            piece['shape'] = rotated

            if not self.valid_move(piece, piece['x'], piece['y']):
                piece['shape'] = old_shape
        except Exception:
            pass

    def is_line_complete(self, line):
        """Проверяет, полностью ли заполнена линия"""
        try:
            for cell in line:
                if not cell or cell == 0:
                    return False
            return True
        except Exception:
            return False

    def clear_lines(self):
        """Очищает заполненные линии"""
        try:
            complete_lines = []
            for y in range(GRID_HEIGHT):
                if self.is_line_complete(self.grid[y]):
                    complete_lines.append(y)

            if not complete_lines:
                self.combo = 0
                return False

            current_time = pygame.time.get_ticks()
            if current_time - self.last_clear_time < 2000:
                self.combo += 1
            else:
                self.combo = 1
            self.last_clear_time = current_time

            for line in complete_lines:
                for x in range(GRID_WIDTH):
                    for _ in range(3):
                        self.particles.append(Particle(
                            self.GRID_OFFSET_X + x * self.BLOCK_SIZE + self.BLOCK_SIZE // 2,
                            self.GRID_OFFSET_Y + line * self.BLOCK_SIZE + self.BLOCK_SIZE // 2,
                            self.grid[line][x]
                        ))

            new_grid = []
            lines_cleared = 0

            for y in range(GRID_HEIGHT - 1, -1, -1):
                if y not in complete_lines:
                    new_grid.insert(0, self.grid[y].copy())
                else:
                    lines_cleared += 1

            for _ in range(lines_cleared):
                new_grid.insert(0, [0] * GRID_WIDTH)

            self.grid = new_grid

            base_scores = {1: 100, 2: 300, 3: 500, 4: 800}
            base_score = base_scores.get(lines_cleared, 0)
            combo_multiplier = 1 + (self.combo * 0.5)

            self.score += int(base_score * self.level * combo_multiplier)
            self.lines_cleared += lines_cleared
            self.level = max(1, self.lines_cleared // 10 + 1)
            self.fall_speed = max(50, 500 - (self.level - 1) * 45)

            return True

        except Exception:
            return False

    def lock_piece(self):
        """Фиксирует фигуру на игровом поле"""
        try:
            piece = self.current_piece

            for i, row in enumerate(piece['shape']):
                for j, cell in enumerate(row):
                    if cell:
                        grid_y = piece['y'] + i
                        grid_x = piece['x'] + j

                        # Проверяем, что позиция внутри игрового поля
                        if 0 <= grid_y < GRID_HEIGHT and 0 <= grid_x < GRID_WIDTH:
                            self.grid[grid_y][grid_x] = piece['color']

            self.clear_lines()

            self.current_piece = self.next_piece
            self.next_piece = self.new_piece()

            # Проверяем позицию новой фигуры
            if not self.valid_move(self.current_piece, self.current_piece['x'], self.current_piece['y']):
                self.game_over = True
                self.game_state = "game_over"

        except Exception:
            self.game_over = True
            self.game_state = "game_over"

    def draw_block(self, x, y, color, size=None):
        """Рисует обычный блок без свечения"""
        if size is None:
            size = self.BLOCK_SIZE

        try:
            main_color = COLOR_GRADIENTS[color][1]
            light_color = COLOR_GRADIENTS[color][2]
            dark_color = COLOR_GRADIENTS[color][0]

            rect = pygame.Rect(x, y, size, size)

            pygame.draw.rect(self.screen, main_color, rect)

            border_width = max(1, size // 15)

            pygame.draw.rect(self.screen, light_color,
                             (x, y, size, border_width))
            pygame.draw.rect(self.screen, light_color,
                             (x, y, border_width, size))

            pygame.draw.rect(self.screen, dark_color,
                             (x, y + size - border_width, size, border_width))
            pygame.draw.rect(self.screen, dark_color,
                             (x + size - border_width, y, border_width, size))

        except Exception:
            pygame.draw.rect(self.screen, color, (x, y, size, size))

    def draw_glowing_block(self, x, y, color, size=None, glow_intensity=1.0):
        """Рисует блок с эффектом свечения (ТОЛЬКО для главного меню)"""
        if size is None:
            size = self.BLOCK_SIZE

        try:
            main_color = COLOR_GRADIENTS[color][1]
            light_color = COLOR_GRADIENTS[color][2]
            dark_color = COLOR_GRADIENTS[color][0]

            rect = pygame.Rect(x, y, size, size)

            if glow_intensity > 0:
                glow_size = int(size * 0.3 * glow_intensity)
                for i in range(glow_size, 0, -1):
                    alpha = int(50 * (i / glow_size) * glow_intensity)
                    glow_color = (*main_color[:3], alpha)
                    glow_rect = rect.inflate(i * 2, i * 2)
                    glow_surf = pygame.Surface(glow_rect.size, pygame.SRCALPHA)
                    pygame.draw.rect(glow_surf, glow_color, (0, 0, *glow_rect.size),
                                     border_radius=max(2, size // 6))
                    self.screen.blit(glow_surf, glow_rect)

            pygame.draw.rect(self.screen, main_color, rect, border_radius=max(3, size // 6))

            border_width = max(2, size // 10)

            pygame.draw.rect(self.screen, light_color,
                             (x, y, size, border_width), border_radius=2)
            pygame.draw.rect(self.screen, light_color,
                             (x, y, border_width, size), border_radius=2)

            pygame.draw.rect(self.screen, dark_color,
                             (x, y + size - border_width, size, border_width), border_radius=2)
            pygame.draw.rect(self.screen, dark_color,
                             (x + size - border_width, y, border_width, size), border_radius=2)

            highlight = pygame.Surface((size - border_width * 2, size - border_width * 2), pygame.SRCALPHA)
            highlight_alpha = 40 if glow_intensity > 0 else 60
            highlight.fill((255, 255, 255, highlight_alpha))
            self.screen.blit(highlight, (x + border_width, y + border_width))

        except Exception:
            pygame.draw.rect(self.screen, color, (x, y, size, size))

    def draw_grid(self):
        """Рисует игровое поле с правильным позиционированием"""
        try:
            grid_rect = pygame.Rect(self.GRID_OFFSET_X, self.GRID_OFFSET_Y, self.GRID_AREA_WIDTH, self.GRID_AREA_HEIGHT)
            pygame.draw.rect(self.screen, DARK_BG, grid_rect)

            # Проверяем, не выходит ли игровое поле за границы экрана
            visible_height = min(self.GRID_AREA_HEIGHT, self.SCREEN_HEIGHT - self.GRID_OFFSET_Y - 20)

            # Вертикальные линии сетки
            for x in range(GRID_WIDTH + 1):
                alpha = 80 if x % 5 == 0 else 40
                line_color = (*GRID_COLOR[:3], alpha)
                pygame.draw.line(self.screen, line_color,
                                 (self.GRID_OFFSET_X + x * self.BLOCK_SIZE, self.GRID_OFFSET_Y),
                                 (self.GRID_OFFSET_X + x * self.BLOCK_SIZE, self.GRID_OFFSET_Y + visible_height), 1)

            # Горизонтальные линии сетки
            for y in range(GRID_HEIGHT + 1):
                alpha = 80 if y % 5 == 0 else 40
                line_color = (*GRID_COLOR[:3], alpha)
                line_y = self.GRID_OFFSET_Y + y * self.BLOCK_SIZE
                if line_y <= self.SCREEN_HEIGHT:  # Рисуем только видимые линии
                    pygame.draw.line(self.screen, line_color,
                                     (self.GRID_OFFSET_X, line_y),
                                     (self.GRID_OFFSET_X + self.GRID_AREA_WIDTH, line_y), 1)

            # Отрисовка блоков на поле - только видимых
            for y in range(GRID_HEIGHT):
                for x in range(GRID_WIDTH):
                    if self.grid[y][x]:
                        block_y = self.GRID_OFFSET_Y + y * self.BLOCK_SIZE
                        if block_y < self.SCREEN_HEIGHT:  # Рисуем только видимые блоки
                            self.draw_block(
                                self.GRID_OFFSET_X + x * self.BLOCK_SIZE,
                                block_y,
                                self.grid[y][x]
                            )

        except Exception as e:
            print(f"Ошибка в draw_grid: {e}")

    def draw_piece(self, piece):
        """Рисует текущую фигуру с учетом вертикального смещения"""
        try:
            for i, row in enumerate(piece['shape']):
                for j, cell in enumerate(row):
                    if cell:
                        x = self.GRID_OFFSET_X + (piece['x'] + j) * self.BLOCK_SIZE
                        y = self.GRID_OFFSET_Y + (piece['y'] + i) * self.BLOCK_SIZE
                        if y < self.SCREEN_HEIGHT:  # Рисуем только видимые блоки
                            self.draw_block(x, y, piece['color'])
        except Exception as e:
            print(f"Ошибка в draw_piece: {e}")

    def draw_shadow(self):
        """Рисует тень текущей фигуры с учетом вертикального смещения"""
        try:
            shadow_y = self.current_piece['y']
            while self.valid_move(self.current_piece, self.current_piece['x'], shadow_y + 1):
                shadow_y += 1

            # Ограничиваем максимальную позицию тени
            max_shadow_y = GRID_HEIGHT - len(self.current_piece['shape'])
            shadow_y = min(shadow_y, max_shadow_y)

            if shadow_y > self.current_piece['y']:
                for i, row in enumerate(self.current_piece['shape']):
                    for j, cell in enumerate(row):
                        if cell:
                            x = self.GRID_OFFSET_X + (self.current_piece['x'] + j) * self.BLOCK_SIZE
                            y = self.GRID_OFFSET_Y + (shadow_y + i) * self.BLOCK_SIZE
                            if y < self.SCREEN_HEIGHT:  # Рисуем только видимые тени
                                shadow_surface = pygame.Surface((self.BLOCK_SIZE, self.BLOCK_SIZE), pygame.SRCALPHA)
                                shadow_color = (*self.current_piece['color'][:3], 40)
                                pygame.draw.rect(shadow_surface, shadow_color, (0, 0, self.BLOCK_SIZE, self.BLOCK_SIZE))
                                self.screen.blit(shadow_surface, (x, y))
        except Exception as e:
            print(f"Ошибка в draw_shadow: {e}")

    def draw_ui(self):
        """Рисует пользовательский интерфейс во время игры с увеличенным пространством"""
        try:
            info_panel_x = self.INFO_PANEL_X
            info_panel_y = self.GRID_OFFSET_Y

            # Заголовок
            title_text = "ТЕТРИС"
            title = self.font.render(title_text, True, NEON_BLUE)
            self.screen.blit(title, (info_panel_x, info_panel_y + 20))

            # Панель статистики - адаптируем высоту под доступное пространство
            panel_width = self.INFO_PANEL_WIDTH
            panel_height = min(150, self.SCREEN_HEIGHT - info_panel_y - 200)  # Ограничиваем высоту
            panel_rect = pygame.Rect(info_panel_x, info_panel_y + 60, panel_width, panel_height)

            pygame.draw.rect(self.screen, DARK_PANEL, panel_rect, border_radius=10)
            pygame.draw.rect(self.screen, NEON_BLUE, panel_rect, 2, border_radius=10)

            stats_y_start = info_panel_y + 80
            line_height = 28  # Увеличен межстрочный интервал

            stats = [
                (f"Счет: {self.score}", stats_y_start),
                (f"Уровень: {self.level}", stats_y_start + line_height),
                (f"Линии: {self.lines_cleared}", stats_y_start + line_height * 2),
                (f"Комбо: x{self.combo}", stats_y_start + line_height * 3),
            ]

            # Ограничиваем количество отображаемой статистики для маленьких экранов
            max_stats = min(5, panel_height // line_height - 1)
            for i, (text, y_pos) in enumerate(stats[:max_stats]):
                text_surface = self.font.render(text, True, WHITE)
                self.screen.blit(text_surface, (info_panel_x + 15, y_pos))

            # Панель следующей фигуры - адаптируем позицию
            next_y_pos = info_panel_y + 60 + panel_height + 20
            if next_y_pos + 140 < self.SCREEN_HEIGHT:  # Проверяем, помещается ли панель
                next_text = "СЛЕДУЮЩАЯ:"
                next_surface = self.font.render(next_text, True, NEON_GREEN)
                self.screen.blit(next_surface, (info_panel_x, next_y_pos))

                next_panel_size = min(140, self.INFO_PANEL_WIDTH - 20)
                next_panel = pygame.Rect(info_panel_x, next_y_pos + 30, next_panel_size, next_panel_size)
                pygame.draw.rect(self.screen, DARK_PANEL, next_panel, border_radius=10)
                pygame.draw.rect(self.screen, NEON_GREEN, next_panel, 2, border_radius=10)

                # Отрисовка следующей фигуры
                piece = self.next_piece
                demo_block_size = max(20, self.BLOCK_SIZE - 8)
                start_x = info_panel_x + next_panel_size // 2 - len(piece['shape'][0]) * demo_block_size // 2
                start_y = next_y_pos + 30 + next_panel_size // 2 - len(piece['shape']) * demo_block_size // 2

                for i, row in enumerate(piece['shape']):
                    for j, cell in enumerate(row):
                        if cell:
                            x = start_x + j * demo_block_size
                            y = start_y + i * demo_block_size
                            self.draw_block(x, y, piece['color'], demo_block_size)

            # Панель управления - адаптируем позицию
            controls_y = min(info_panel_y + 470, self.SCREEN_HEIGHT - 150)
            line_spacing = 24

            controls = [
                "УПРАВЛЕНИЕ:",
                "← →   Движение влево/вправо",
                "↑     Поворот фигуры",
                "↓     Ускоренное падение",
                "ПРОБЕЛ  Мгновенное падение",
                "P     Пауза/продолжить",
                "ESC   Выход в меню"
            ]

            # Ограничиваем количество отображаемых элементов управления
            max_controls = min(len(controls), (self.SCREEN_HEIGHT - controls_y) // line_spacing)
            for i, control in enumerate(controls[:max_controls]):
                color = NEON_YELLOW if i == 0 else (200, 200, 200)
                text_size = self.font if i == 0 else self.small_font
                text = text_size.render(control, True, color)
                self.screen.blit(text, (info_panel_x + 10, controls_y + i * line_spacing))

            # Оверлей паузы
            if self.paused and not self.game_over:
                overlay = pygame.Surface((self.SCREEN_WIDTH, self.SCREEN_HEIGHT), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 160))
                self.screen.blit(overlay, (0, 0))

                pause_text = "ПАУЗА"
                pause_surface = self.title_font.render(pause_text, True, NEON_YELLOW)

                pause_bg = pygame.Rect(0, 0, pause_surface.get_width() + 60, pause_surface.get_height() + 30)
                pause_bg.center = (self.SCREEN_WIDTH // 2, self.SCREEN_HEIGHT // 2)
                pygame.draw.rect(self.screen, DARK_PANEL, pause_bg, border_radius=15)
                pygame.draw.rect(self.screen, NEON_YELLOW, pause_bg, 3, border_radius=15)

                self.screen.blit(pause_surface,
                                 (self.SCREEN_WIDTH // 2 - pause_surface.get_width() // 2,
                                  self.SCREEN_HEIGHT // 2 - pause_surface.get_height() // 2))

        except Exception as e:
            print(f"Ошибка в draw_ui: {e}")

    def draw_glowing_title(self, text, font, x, y):
        """Рисует текст с красивой подсветкой и эффектом свечения"""
        # Создаем основную текстовую поверхность
        text_surface = font.render(text, True, WHITE)
        text_rect = text_surface.get_rect(center=(x, y))

        # Создаем поверхность для эффекта свечения
        glow_surface = pygame.Surface((text_rect.width + 40, text_rect.height + 40), pygame.SRCALPHA)

        # Анимация пульсации свечения
        pulse = (math.sin(pygame.time.get_ticks() * 0.004) + 1) * 0.3 + 0.4

        # Рисуем многослойное свечение
        for i in range(20, 0, -2):
            alpha = int(30 * (i / 20) * pulse)
            glow_color = (100, 200, 255, alpha)  # Голубое свечение

            # Создаем размытый эффект
            glow_rect = pygame.Rect(0, 0, text_rect.width + i, text_rect.height + i)
            glow_rect.center = (glow_surface.get_width() // 2, glow_surface.get_height() // 2)

            # Рисуем эллипсы для создания мягкого свечения
            pygame.draw.ellipse(glow_surface, glow_color, glow_rect)

        # Наложение градиентных цветов на текст
        gradient_colors = [
            (255, 50, 50),  # Красный
            (255, 150, 50),  # Оранжевый
            (255, 255, 50),  # Желтый
            (50, 255, 50),  # Зеленый
            (50, 150, 255),  # Голубой
            (150, 50, 255),  # Фиолетовый
            (255, 50, 150)  # Розовый
        ]

        # Создаем градиентную поверхность
        gradient_surface = pygame.Surface(text_surface.get_size(), pygame.SRCALPHA)
        for i in range(text_surface.get_width()):
            color_index = int((i / text_surface.get_width()) * (len(gradient_colors) - 1))
            next_color_index = min(color_index + 1, len(gradient_colors) - 1)

            # Интерполяция между цветами
            progress = (i / text_surface.get_width()) * (len(gradient_colors) - 1) - color_index
            r = int(gradient_colors[color_index][0] * (1 - progress) + gradient_colors[next_color_index][0] * progress)
            g = int(gradient_colors[color_index][1] * (1 - progress) + gradient_colors[next_color_index][1] * progress)
            b = int(gradient_colors[color_index][2] * (1 - progress) + gradient_colors[next_color_index][2] * progress)

            pygame.draw.line(gradient_surface, (r, g, b, 255), (i, 0), (i, text_surface.get_height()))

        # Применяем текстуру к градиенту
        gradient_surface.blit(text_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

        # Рисуем белую обводку вокруг текста
        outline_surface = pygame.Surface((text_rect.width + 4, text_rect.height + 4), pygame.SRCALPHA)
        outline_text = font.render(text, True, (255, 255, 255, 200))
        outline_surface.blit(outline_text, (2, 2))

        # Собираем все вместе
        self.screen.blit(glow_surface, (text_rect.x - 20, text_rect.y - 20))
        self.screen.blit(outline_surface, (text_rect.x - 2, text_rect.y - 2))
        self.screen.blit(gradient_surface, text_rect)

    def draw_menu(self):
        """Рисует главное меню с адаптивным позиционированием"""
        try:
            self.screen.fill(DARK_BG)

            self.update_menu_particles()

            # Заголовок с красивой подсветкой
            title_text = "ТЕТРИС"
            title_x = self.SCREEN_WIDTH // 2

            # Адаптируем позицию заголовка в зависимости от высоты экрана
            if self.SCREEN_HEIGHT <= 600:
                title_y = self.SCREEN_HEIGHT // 5
            else:
                title_y = self.SCREEN_HEIGHT // 4

            # Рисуем заголовок с эффектом свечения
            self.draw_glowing_title(title_text, self.title_font, title_x, title_y)

            # Подзаголовок - Студенческое издание
            subtitle_text = "Студенческое издание"
            subtitle = self.subtitle_font.render(subtitle_text, True, NEON_GREEN)
            subtitle_x = self.SCREEN_WIDTH // 2 - subtitle.get_width() // 2
            self.screen.blit(subtitle, (subtitle_x, title_y + self.title_font.get_height() + 15))

            # Адаптируем позицию кнопок в зависимости от разрешения
            if self.SCREEN_HEIGHT <= 600:
                buttons_start_y = self.SCREEN_HEIGHT // 2 - 30
            else:
                buttons_start_y = self.SCREEN_HEIGHT // 2 - 20

            # Обновляем позиции кнопок
            res_settings = self.get_current_resolution_settings()
            button_width = res_settings["button_width"]
            button_height = res_settings["button_height"]
            center_x = self.SCREEN_WIDTH // 2 - button_width // 2

            self.start_button.rect = pygame.Rect(
                center_x, buttons_start_y,
                button_width, button_height
            )

            self.settings_button.rect = pygame.Rect(
                center_x, buttons_start_y + button_height + 15,
                button_width, button_height
            )

            self.quit_button.rect = pygame.Rect(
                center_x, buttons_start_y + (button_height + 15) * 2,
                button_width, button_height
            )

            # Кнопки
            self.start_button.draw(self.screen)
            self.settings_button.draw(self.screen)
            self.quit_button.draw(self.screen)

            # Демонстрация фигур (без надписи)
            self.draw_menu_demo()

        except Exception as e:
            print(f"Ошибка в draw_menu: {e}")

    def update_menu_particles(self):
        """Обновляет частицы в меню"""
        if random.random() < 0.3:
            self.particles.append(Particle(
                random.randint(0, self.SCREEN_WIDTH),
                self.SCREEN_HEIGHT + 10,
                random.choice(COLORS)
            ))

        self.particles = [p for p in self.particles if p.update()]
        for particle in self.particles:
            particle.draw(self.screen)

    def draw_settings(self):
        """Рисует меню настроек с оптимизированными текстами"""
        try:
            self.screen.fill(DARK_BG)

            # Заголовок настроек
            title_text = "НАСТРОЙКИ"
            title = self.settings_title_font.render(title_text, True, NEON_BLUE)
            title_x = self.SCREEN_WIDTH // 2 - title.get_width() // 2
            title_y = self.SCREEN_HEIGHT // 8
            self.screen.blit(title, (title_x, title_y))

            # Информация о текущих настройках
            pending_res = RESOLUTIONS[self.pending_resolution]["name"]
            pending_mode = "Полный экран" if self.pending_fullscreen else "Оконный"
            settings_text = f"Будут применены: {pending_res} | {pending_mode}"
            settings_surface = self.settings_font.render(settings_text, True, NEON_YELLOW)
            settings_x = self.SCREEN_WIDTH // 2 - settings_surface.get_width() // 2
            self.screen.blit(settings_surface, (settings_x, title_y + self.settings_title_font.get_height() + 15))

            # Заголовок выбора разрешения
            resolution_text = "ВЫБЕРИТЕ РАЗРЕШЕНИЕ:"
            resolution_surface = self.settings_font.render(resolution_text, True, NEON_GREEN)
            res_x = self.SCREEN_WIDTH // 2 - resolution_surface.get_width() // 2
            self.screen.blit(resolution_surface, (res_x, title_y + self.settings_title_font.get_height() + 45))

            # Кнопки разрешения
            for button in self.resolution_buttons:
                button.draw(self.screen)

            # Кнопка режима отображения
            self.mode_button.draw(self.screen)

            # Кнопка применения
            self.apply_button.draw(self.screen)

            # Кнопка назад
            self.back_button.draw(self.screen)

            # Подсказка
            hint_text = "Нажмите 'ПРИМЕНИТЬ' для сохранения настроек"
            hint_surface = self.small_font.render(hint_text, True, (180, 180, 200))
            hint_x = self.SCREEN_WIDTH // 2 - hint_surface.get_width() // 2
            self.screen.blit(hint_surface, (hint_x, self.SCREEN_HEIGHT - 40))

        except Exception:
            pass

    def draw_menu_demo(self):
        """Рисует демонстрацию фигур в меню с адаптивным позиционированием"""
        try:
            # Адаптируем позицию демонстрации в зависимости от разрешения
            if self.SCREEN_HEIGHT <= 600:
                # Для маленьких экранов - располагаем ближе к низу, но с отступом от кнопок
                demo_y = self.SCREEN_HEIGHT * 3 // 4 + 20
            elif self.SCREEN_HEIGHT <= 720:
                # Для средних экранов
                demo_y = self.SCREEN_HEIGHT * 3 // 4 + 10
            else:
                # Для больших экранов
                demo_y = self.SCREEN_HEIGHT * 3 // 4

            # Показываем все фигуры
            demo_shapes = SHAPES
            demo_colors = COLORS

            # Адаптируем размер блоков демонстрации
            if self.SCREEN_HEIGHT <= 600:
                demo_block_size = max(14, self.BLOCK_SIZE - 10)  # Меньше для маленьких экранов
            elif self.SCREEN_HEIGHT <= 720:
                demo_block_size = max(16, self.BLOCK_SIZE - 8)
            else:
                demo_block_size = max(20, self.BLOCK_SIZE - 6)

            total_width = 0
            max_shape_height = 0
            shape_widths = []

            for shape in demo_shapes:
                shape_width = len(shape[0]) * demo_block_size
                shape_widths.append(shape_width)
                total_width += shape_width
                max_shape_height = max(max_shape_height, len(shape) * demo_block_size)

            # Адаптируем отступы между фигурами
            if self.SCREEN_WIDTH <= 800:
                shape_spacing = 15
            else:
                shape_spacing = 25

            total_width += (len(demo_shapes) - 1) * shape_spacing

            start_x = self.SCREEN_WIDTH // 2 - total_width // 2
            current_x = start_x

            pulse = (math.sin(pygame.time.get_ticks() * 0.005) + 1) * 0.2 + 0.6

            for i, (shape, color) in enumerate(zip(demo_shapes, demo_colors)):
                shape_width = shape_widths[i]
                shape_height = len(shape) * demo_block_size

                y = demo_y + (max_shape_height - shape_height) // 2

                for row_idx, row in enumerate(shape):
                    for col_idx, cell in enumerate(row):
                        if cell:
                            block_x = current_x + col_idx * demo_block_size
                            block_y = y + row_idx * demo_block_size
                            self.draw_glowing_block(block_x, block_y, color, demo_block_size, glow_intensity=pulse)

                current_x += shape_width + shape_spacing

        except Exception as e:
            print(f"Ошибка в draw_menu_demo: {e}")

    def draw_game_over(self):
        """Рисует экран окончания игры"""
        try:
            overlay = pygame.Surface((self.SCREEN_WIDTH, self.SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))

            if self.SCREEN_WIDTH <= 800:
                panel_width = 400
                panel_height = 350
                padding = 20
            elif self.SCREEN_WIDTH <= 1280:
                panel_width = 450
                panel_height = 380
                padding = 25
            else:
                panel_width = 500
                panel_height = 420
                padding = 30

            panel_rect = pygame.Rect(
                self.SCREEN_WIDTH // 2 - panel_width // 2,
                self.SCREEN_HEIGHT // 2 - panel_height // 2,
                panel_width, panel_height
            )

            pygame.draw.rect(self.screen, DARK_PANEL, panel_rect, border_radius=15)
            pygame.draw.rect(self.screen, RED, panel_rect, 3, border_radius=15)

            game_over_text = "ИГРА ОКОНЧЕНА"
            game_over_surface = self.game_over_font.render(game_over_text, True, RED)
            self.screen.blit(game_over_surface,
                             (self.SCREEN_WIDTH // 2 - game_over_surface.get_width() // 2,
                              panel_rect.y + padding))

            stats_start_y = panel_rect.y + padding + 70
            line_spacing = 32

            stats = [
                (f"Финальный счет: {self.score}", stats_start_y),
                (f"Достигнутый уровень: {self.level}", stats_start_y + line_spacing),
                (f"Очищено линий: {self.lines_cleared}", stats_start_y + line_spacing * 2),
                (f"Максимальное комбо: x{self.combo}", stats_start_y + line_spacing * 3)
            ]

            for text, y_pos in stats:
                text_surface = self.menu_font.render(text, True, WHITE)
                self.screen.blit(text_surface,
                                 (self.SCREEN_WIDTH // 2 - text_surface.get_width() // 2, y_pos))

            menu_button, restart_button = self.create_game_over_buttons()

            menu_button.draw(self.screen)
            restart_button.draw(self.screen)

            return menu_button, restart_button

        except Exception:
            return None, None

    def run(self):
        """Главный игровой цикл"""
        running = True
        mouse_click = False

        try:
            while running:
                current_time = pygame.time.get_ticks()
                mouse_click = False
                mouse_pos = pygame.mouse.get_pos()

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            mouse_click = True

                    if event.type == pygame.KEYDOWN:
                        if self.game_state == "game":
                            if event.key == pygame.K_ESCAPE:
                                self.game_state = "menu"

                            if event.key == pygame.K_p:
                                self.paused = not self.paused

                            if not self.paused and not self.game_over:
                                if event.key == pygame.K_LEFT:
                                    if self.valid_move(self.current_piece, self.current_piece['x'] - 1,
                                                       self.current_piece['y']):
                                        self.current_piece['x'] -= 1
                                elif event.key == pygame.K_RIGHT:
                                    if self.valid_move(self.current_piece, self.current_piece['x'] + 1,
                                                       self.current_piece['y']):
                                        self.current_piece['x'] += 1
                                elif event.key == pygame.K_DOWN:
                                    if self.valid_move(self.current_piece, self.current_piece['x'],
                                                       self.current_piece['y'] + 1):
                                        # Проверяем, не выходит ли фигура за нижнюю границу
                                        max_y = GRID_HEIGHT - len(self.current_piece['shape'])
                                        if self.current_piece['y'] + 1 <= max_y:
                                            self.current_piece['y'] += 1
                                elif event.key == pygame.K_UP:
                                    self.rotate_piece(self.current_piece)
                                elif event.key == pygame.K_SPACE:
                                    # Мгновенное падение с проверкой границ
                                    while self.valid_move(self.current_piece, self.current_piece['x'],
                                                          self.current_piece['y'] + 1):
                                        max_y = GRID_HEIGHT - len(self.current_piece['shape'])
                                        if self.current_piece['y'] + 1 > max_y:
                                            break
                                        self.current_piece['y'] += 1
                                    self.lock_piece()

                if self.game_state == "menu":
                    self.start_button.check_hover(mouse_pos)
                    self.settings_button.check_hover(mouse_pos)
                    self.quit_button.check_hover(mouse_pos)

                    if self.start_button.is_clicked(mouse_pos, mouse_click):
                        self.reset_game()
                        self.game_state = "game"

                    if self.settings_button.is_clicked(mouse_pos, mouse_click):
                        self.pending_resolution = self.current_resolution
                        self.pending_fullscreen = self.fullscreen
                        self.create_settings_buttons()
                        self.game_state = "settings"

                    if self.quit_button.is_clicked(mouse_pos, mouse_click):
                        running = False

                elif self.game_state == "settings":
                    for i, button in enumerate(self.resolution_buttons):
                        button.check_hover(mouse_pos)
                        if button.is_clicked(mouse_pos, mouse_click):
                            self.pending_resolution = i
                            self.create_settings_buttons()

                    self.mode_button.check_hover(mouse_pos)
                    if self.mode_button.is_clicked(mouse_pos, mouse_click):
                        self.pending_fullscreen = not self.pending_fullscreen
                        self.create_settings_buttons()

                    self.apply_button.check_hover(mouse_pos)
                    if self.apply_button.is_clicked(mouse_pos, mouse_click):
                        self.apply_pending_settings()

                    self.back_button.check_hover(mouse_pos)
                    if self.back_button.is_clicked(mouse_pos, mouse_click):
                        self.game_state = "menu"

                elif self.game_state == "game" and not self.paused:
                    if current_time - self.last_fall_time > self.fall_speed:
                        self.last_fall_time = current_time
                        if self.valid_move(self.current_piece, self.current_piece['x'], self.current_piece['y'] + 1):
                            # Проверяем, не выходит ли фигура за нижнюю границу
                            max_y = GRID_HEIGHT - len(self.current_piece['shape'])
                            if self.current_piece['y'] + 1 <= max_y:
                                self.current_piece['y'] += 1
                        else:
                            self.lock_piece()

                elif self.game_state == "game_over":
                    menu_button, restart_button = self.draw_game_over()

                    if menu_button and menu_button.is_clicked(mouse_pos, mouse_click):
                        self.game_state = "menu"

                    if restart_button and restart_button.is_clicked(mouse_pos, mouse_click):
                        self.reset_game()
                        self.game_state = "game"

                if self.game_state == "menu":
                    self.draw_menu()
                elif self.game_state == "settings":
                    self.draw_settings()
                elif self.game_state == "game":
                    self.screen.fill(DARK_BG)
                    self.draw_grid()

                    self.grid_particles = [p for p in self.grid_particles if p.update()]
                    for particle in self.grid_particles:
                        particle.draw(self.screen)

                    if not self.game_over:
                        self.draw_shadow()
                        self.draw_piece(self.current_piece)

                    self.draw_ui()

                pygame.display.update()
                self.clock.tick(60)

            pygame.quit()

        except Exception as e:
            print(f"Критическая ошибка: {e}")
            import traceback
            traceback.print_exc()
            pygame.quit()


if __name__ == "__main__":
    print("Запуск Тетрис...")
    game = Tetris()
    game.run()