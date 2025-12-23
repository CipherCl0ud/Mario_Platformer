import os
import pygame

TILE_SIZE = 32

# . = empty, X = ground/platform, C = coin, F = flag/door
LEVELS = [
    # --- Level 1: simple ---
    [
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "..............XXX....C..",
        ".......................X",
        "..........XXX...........",
        "........................",
        "XXXXXXXXXXXX....XXXXXXF.",
    ],

    # --- Level 2: stairs and gaps ---
    [
        "........................",
        "........................",
        "........................",
        "...............C........",
        "..............XXX.......",
        ".....................C..",
        ".....XXX................",
        "...............XXX......",
        "........................",
        "XXXXXXX....XXXXXXXXXF...",
    ],

    # --- Level 3: higher platforms ---
    [
        "........................",
        "........................",
        "........C...............",
        ".......XXX..............",
        "........................",
        "..................C.....",
        "............XXXX........",
        "........................",
        "........................",
        "XXXXXXXX........XXXXXF..",
    ],

    # --- Level 4: floating islands ---
    [
        "........................",
        "........................",
        ".........C..............",
        "........XXX.............",
        "........................",
        "....................C...",
        "......XXX...............",
        "........................",
        "........................",
        "XXXXXX......XXXXXXXXXF..",
    ],

    # --- Level 5: longer run to flag ---
    [
        "........................",
        "........................",
        "........................",
        "........C...............",
        "........XXX.............",
        ".....................C..",
        "....XXX........XXX......",
        "........................",
        "........................",
        "XXXXXX......XXXXXXXXXXF.",
    ],
]


class Level:
    def __init__(self, index: int):
        self.index = index

        self.tiles: list[pygame.Rect] = []
        self.coins: list[pygame.Rect] = []
        self.flag: pygame.Rect | None = None

        self.tile_image: pygame.Surface | None = None
        self.coin_image: pygame.Surface | None = None
        self.flag_image: pygame.Surface | None = None

        self._load_images()
        self._build_level()

    def _load_images(self):
        base = r"D:\Project\MarioPlatformer\assets"
        tile_path = os.path.join(base, "tiles", "ground_img.png")
        coin_path = os.path.join(base, "tiles", "coin.png")   # optional
        flag_path = r"D:\Project\MarioPlatformer\assets\tiles\Flag.png"

        # ----- ground tile -----
        tile_img = pygame.image.load(tile_path).convert()
        tile_img = pygame.transform.scale(tile_img, (TILE_SIZE, TILE_SIZE))
        self.tile_image = tile_img

        # ----- coin (fallback to yellow circle if missing) -----
        if os.path.exists(coin_path):
            cimg = pygame.image.load(coin_path).convert_alpha()
            self.coin_image = pygame.transform.scale(
                cimg, (TILE_SIZE // 2, TILE_SIZE // 2)
            )
        else:
            self.coin_image = None

        # ----- flag: keep alpha, remove white background -----
        if os.path.exists(flag_path):
            fimg = pygame.image.load(flag_path).convert_alpha()

            # turn nearly white pixels fully transparent
            w, h = fimg.get_size()
            for y in range(h):
                for x in range(w):
                    r, g, b, a = fimg.get_at((x, y))
                    if r > 240 and g > 240 and b > 240:
                        fimg.set_at((x, y), (r, g, b, 0))

            fimg = pygame.transform.scale(
                fimg, (TILE_SIZE, int(TILE_SIZE * 1.5))
            )
            self.flag_image = fimg
        else:
            self.flag_image = None

    def _build_level(self):
        layout = LEVELS[self.index]
        self.tiles.clear()
        self.coins.clear()
        self.flag = None

        for row_index, row in enumerate(layout):
            for col_index, cell in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                if cell == "X":
                    self.tiles.append(pygame.Rect(x, y, TILE_SIZE, TILE_SIZE))
                elif cell == "C":
                    self.coins.append(
                        pygame.Rect(
                            x + TILE_SIZE // 4,
                            y + TILE_SIZE // 4,
                            TILE_SIZE // 2,
                            TILE_SIZE // 2,
                        )
                    )
                elif cell == "F":
                    self.flag = pygame.Rect(
                        x,
                        y - TILE_SIZE // 2,
                        TILE_SIZE,
                        int(TILE_SIZE * 1.5),
                    )

    def draw(self, surface: pygame.Surface, cam_x: int):
        # ground / platforms
        for rect in self.tiles:
            surface.blit(self.tile_image, (rect.x - cam_x, rect.y))

        # coins
        for rect in self.coins:
            if self.coin_image:
                surface.blit(self.coin_image, (rect.x - cam_x, rect.y))
            else:
                pygame.draw.circle(
                    surface,
                    (255, 215, 0),
                    (rect.x - cam_x + rect.w // 2, rect.y + rect.h // 2),
                    rect.w // 2,
                )

        # flag / door
        if self.flag:
            if self.flag_image:
                surface.blit(self.flag_image, (self.flag.x - cam_x, self.flag.y))
            else:
                pygame.draw.rect(
                    surface,
                    (0, 255, 0),
                    (self.flag.x - cam_x, self.flag.y, self.flag.w, self.flag.h),
                )
