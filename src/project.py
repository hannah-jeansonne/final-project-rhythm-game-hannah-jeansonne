import pygame
import math
from pygame import mixer
from beat_map import *

class Key():
    def __init__(self, x, y, color1, color2, key):
        self.pos = (x, y)
        self.color1 = color1
        self.color2 = color2
        self.key = key

    def draw(self, surface, color):
        if color == 1:
            pygame.draw.circle(surface, self.color1, self.pos, 75)
        if color == 2:
            pygame.draw.circle(surface, self.color2, self.pos, 75)

class Node():
    def __init__(self, line, point, given_fps):
        self.given_fps = given_fps
        self.judgement_line = 950
        self.size = 50
        self.name = 'node'
        self.y = 200
        self.line = line
        self.point = point

    def draw(self, screen):
        if self.line == 1:
            color = (178, 30, 232)
            x = 660
        elif self.line == 2:
            color = (43, 34, 214)
            x = 860
        elif self.line == 3:
            color = (27, 191, 224)
            x = 1060
        elif self.line == 4:
            color = (14, 201, 105)
            x = 1260
        pygame.draw.circle(screen, color, (x, self.y), self.size)

    def move(self, speed):
        self.y += (speed*10/self.given_fps)

    def fix_loc(self, loc = None):
        if loc:
            self.y = loc
        else:
            self.y = self.judgement_line

    def check_border(self):
        if self.y >= self.judgement_line:
            return True
        else:
            return False

class Hold():
    def __init__(self, line, point, length, given_fps):
        self.given_fps = given_fps
        self.judgement_line = 950
        self.size = 50
        self.name = 'hold'
        self.y = 200
        self.length = length
        self.tail = self.y - self.length
        self.holding = False
        self.line = line
        self.point = point
        self.this_judgement_pos = 950

class Distributor():
    def __init__(self, stage_speed, offset, screen, song_name, song_bpm, request_list, given_fps, beat_line_request = False):
        self.screen = screen
        self.speed = stage_speed
        self.offset = offset
        self.dt = ((880 - 200)/self.speed)*100
        self.given_fps = given_fps
        self.fps_error = (1000//self.given_fps)
        self.request_list = request_list
        self.tile_requests = []
        
    def read_tile_request(self):
        for request in self.request_list:
            tile_pattern = request[0]
            beat_pos_of_current_request = int(request[1])
            nodes_to_append_at_current_request = []
            holds_to_append_at_current_request = []
            if len(tile_pattern) != 4:
                raise ValueError("Tile pattern is not 4 character string")
            for i in range(4):
                if tile_pattern[i] == '_':
                    continue
                tile_info = request[2 + i].split('/')
                if tile_pattern[i] == 'N':
                    node = Node(i + 1, int(tile_info[0]), self.given_fps, tile_info[1].strip())
                    nodes_to_append_at_current_request.append(node)
                elif tile_pattern[i] == 'H':
                    length = int(tile_info[1]) * self.speed // 100
                    hold = Hold(i + 1, int(tile_info[0]), length, self.given_fps, tile_info[2].strip())
                    holds_to_append_at_current_request.append(hold)
            self.tile_requests.append([beat_pos_of_current_request, nodes_to_append_at_current_request, holds_to_append_at_current_request])

    def draw(self, screen, screen_update = True):
        if self.line == 1:
            color = (178, 30, 232)
            x = 660
        elif self.line == 2:
            color = (43, 34, 214)
            x = 860
        elif self.line == 3:
            color = (27, 191, 224)
            x = 1060
        elif self.line == 4:
            color = (14, 201, 105)
            x = 1260
        pygame.draw.rect(screen, color, [x-50, max(self.y-self.length, 200), self.size * 2, min(self.length, self.y-info_length)])

    def move(self, speed):
        increment = (speed*10/self.given_fps)
        self.y + increment
        self.this_judgement_pos += increment
        self.tail = self.y - self.length

    def fix_loc(self, loc = None):
        if loc:
            self.y = loc
        else:
            self.y = self.judgement_line

    def check_border(self):
        if self.tail >= self.size:
            return True
        else:
            return False

def initialize_map(clock, song_name, offset):
    map = {'score' : [0],
    'map_info' : get_map(song_name),
    'total_points' : map['map_info'[1]],
    'song_length' : map['map_info'[2]],
    'song_bpm' : map['map_info'[3]],
    'game_fps' : map['map_info'[4]],
    'nodes_on_screen' : [],
    'holds_on_screen' : [],
    'beat_lines' : [],
    'tiles_off_screen' : [],

    # verifier = make verifier class to check when notes are hit
    'bar_pos' : (1920 // 2, 200 // 4),
    'song_progress' : 0,
    'song_start_time' : -1}

    #distributor = distributor class to distribute nodes
    return map
    
def run_map(screen, map, stage_speed):
    for tile in map['nodes_on_screen'] + map['holds_on_screen']:
        tile.move(stage_speed)
        tile.draw(screen)
    
    for tile in map['tiles_off_screen']:
        tile.kill()
    
    #guide lines
    


'''
class Track():
    def __init__(self, x, y, color, key):
        self.pos = (x, y)
        self.color = color
        self.key = key
        

def load(map, keys, surface):
    beats = []
    mixer.music.load(map + ".mp3")
    mixer.music.play()
    f = open(map + ".txt", 'r')
    data = f.readlines()
    lane_centers = [660, 860, 1060, 1260]
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == '0':
                beats.append((lane_centers[x], 0))
    return beats
'''
        

def main ():
    pygame.init()
    mixer.init()
    pygame.display.set_caption("Rhythm Game")
    clock = pygame.time.Clock()
    dt = 0
    resolution = (1920, 1080)
    screen = pygame.display.set_mode(resolution)
    pygame.FULLSCREEN
    keys = [Key(660, 950, (233, 193, 247), (139, 73, 163), pygame.K_a),
            Key(860, 950, (171, 167, 242), (73, 69, 163), pygame.K_s),
            Key(1060, 950, (171, 232, 245), (67, 145, 161), pygame.K_k),
            Key(1260, 950, (182, 250, 216), (60, 150, 104), pygame.K_l)]
    running = True
    # map_beats = load("speed_lvl", keys, screen)
    while running:

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        k = pygame.key.get_pressed()
        screen.fill((0, 0, 0))
        for key in keys:
            if k[key.key]:
                key.draw(screen, 1)
            if not k[key.key]:
                key.draw(screen, 2)
            
        '''
        for beat in map_beats:
            x, y = beat
            pygame.draw.circle(screen, (200,0,0), (x,y), 50)
        '''
        pygame.display.flip()
        dt = clock.tick(12)
        
    pygame.quit()


if __name__ == "__main__":
    main()