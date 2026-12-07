import pygame
import math
from pygame import mixer
from beat_map import *
from map_test import *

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
    def __init__(self, line, point, given_fps, life = 500):
        self.given_fps = given_fps
        self.judgement_line = 950
        self.size = 50
        self.name = 'node'
        self.y = 200
        self.line = line
        self.point = point
        self.life = life
        self.age = 0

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

    def move(self, speed, dt):
        self.y += (speed*10/self.given_fps)
        self.age += dt
        if self.age > self.life:
            self.dead = True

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

class BeatLine():
    def __init__(self, current_beat_time, given_fps, show_beat = False):
        self.name = 'beat line'
        self.y = 200
        self.current_beat_time = current_beat_time
        self.show_beat = show_beat
        self.color = (80,80,80)
        self.width = 2
        self.given_fps = given_fps

    def draw(self, screen):
        pygame.draw.line(screen, (230, 230, 255), [0, self.y], [1920, self.y], self.width)
    
    def move(self, speed):
        self.y += (speed*10/self.given_fps)

    def check_border(self, beat_lines):
        if self.y >= 1920:
            beat_lines.remove(self)
        else:
            pass


class Distributor():
    def __init__(self, stage_speed, offset, screen, song_bpm, request_list, given_fps, beat_line_request = False):
        self.screen = screen
        self.speed = stage_speed
        self.offset = offset
        self.dt = ((880 - 200)/self.speed)*100
        self.given_fps = given_fps
        self.fps_error = (1000//self.given_fps)
        self.request_list = request_list
        self.tile_requests = []
        self.beat_line_request = beat_line_request
        self.beat_lines = []
        self.song_mpb = ((1000 * 60 / song_bpm))
        self.distributor_creation_time = pygame.time.get_ticks()
        self.ready = False
        self.first_request_deploy_time = - self.dt
        self.first_request = []
        self.first_request_time_respect_to_music_start = 0
        self.first_call = True
        self.state_determined = False
        self.music_started = False
        self.read_tile_request()

        
    def read_tile_request(self):
        print(self.request_list)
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
                    node = Node(i + 1, int(tile_info[0]), self.given_fps)
                    nodes_to_append_at_current_request.append(node)
            self.tile_requests.append([beat_pos_of_current_request, nodes_to_append_at_current_request, holds_to_append_at_current_request])
            self.first_request = self.tile_requests[0]
            self.first_request_time_respect_to_music_start = int(self.first_request[0])
            print(self.tile_requests)
        return self.tile_requests

    def get_time(self):
        time = pygame.time.get_ticks() - self.distributor_creation_time
        return time

    def deploy_time(self,first_deploy_time, current_time):
        return abs(first_deploy_time - current_time) <= self.fps_error
    
    def deploy_beat_line(self, current_time, beat_lines):
        beat_lines.append(BeatLine(current_time//self.song_mpb, self.given_fps, show_beat = False))

    def distribute(self, nodes_on_screen, holds_on_screen, beat_lines):
        current_time = self.get_time()
        if self.first_call:
            if current_time != 0:
                self.distributor_creation_time = pygame.time.get_ticks()
                current_time = 0
                self.first_call = False
        if self.beat_line_request and self.deploy_time(int(current_time % self.song_mpb), 0):
            self.deploy_beat_line(current_time, beat_lines)
        if not self.ready:
            if not self.state_determined and current_time > -self.first_request_deploy_time:
                self.state_determine = True
                self.music_started = True
            if current_time >= -self.first_request_deploy_time:
                self.ready = True
        current_time = current_time - (self.offset)
        if not self.tile_requests == []:
            current_request = self.tile_requests[0]
            current_request_deploy_time = int(current_request[0])
            if not self.deploy_time(current_request_deploy_time, current_time):
                return
            while self.deploy_time(current_request_deploy_time, current_time):
                tile_pattern = current_request[0]
                nodes_to_add = current_request[1]
                holds_to_add = current_request[2]
                for node in nodes_to_add:
                    nodes_on_screen.append(node)
                self.tile_requests.remove(current_request)
                if self.tile_requests == []:
                    break
                current_request = self.tile_requests[0]
                current_request_deploy_time = int(current_request[0]) - self.dt

    def near_passed_deploy_time(self, current_time):
        return 0 <= current_time - self.first_request_deploy_time <= 50

    def node_not_deployed(self,node):
        pass


class Verifier():
    def __init__(self, screen, score, speed, bpm, given_fps):
        self.screen = screen
        self.speed = speed
        self.score = score
        self.tiles_to_verify = []
        self.judgement_frames = given_fps//2
        self.judgement_highest_pos = int((self.judgement_frames)*0.7)
        self.judgement_shown = True
        self.judgement_line = 950
        self.verification_show_time = 100
        self.song_bpm = bpm
        song_mpb = ((1000 * 60 // self.song_bpm))
        self.half_bit_pixel_size = int(song_mpb*self.speed/100)/2
        self.appropriate_bit_pixel_size = self.half_bit_pixel_size/2
        self.hit_tolerance = self.appropriate_bit_pixel_size * 0.8
        self.judgement_tolerance = self.appropriate_bit_pixel_size

    def node_check(self, nodes_on_screen, events):
        for node in nodes_on_screen:
            if node.check_border() or self.check_pressed(node, events):
                nodes_on_screen.remove(node)
                self.verify_judgement_node(node)

    def append_verification_tile(self, tile_verification):
        self.tiles_to_verify.append(tile_verification)


    def verify_judgement_node(self, node, enforce_Lost = False):
        point = 0
        result = ''
        detail = ''
        human_error = node.y - self.judgement_line
        if self.judgement_shown:
            detail = 'Early' if ((human_error) <= 0) else 'Late'
        if abs(human_error) <= self.hit_tolerance:
            result = "Good"
            point = node.point*0.8
        else:
            result = "Lost"
            point = 0
        self.append_verification_tile([node, (result, detail), self.judgement_frames])
        self.score += point

    def check_pressed(self, node, events):
        if  (events[pygame.K_a] and node.line == 1) or (events[pygame.K_s] and node.line == 2) or (
            events[pygame.K_k] and node.line == 3) or (events[pygame.K_l] and node.line == 4):
            if abs(node.y - self.judgement_line) <= self.judgement_tolerance:
                return True

    def calc_pos(self, note_stage):
        return (max(self.judgement_highest_pos, note_stage) - self.judgement_highest_pos)
        '''
    def draw_judgement(self):
        for i in range(len(self.tiles_to_verify)-1,-1,-1):
            verification = self.tiles_to_verify[i]
            if verification[2] <= 1:
                self.tiles_to_verify.remove(verification)
            else:
                pass
'''
    


def initialize_map(song_name, offset, screen):
    stage_speed = 75
    map_info = get_map(song_name)
    request_list = map_info[1:]
    score = 0
    total_points = map_info[0][0]
    song_length = map_info[0][0]
    song_bpm = map_info[0][1]
    game_fps = map_info[0][4]
    
    verifier = Verifier(screen, score, stage_speed, int(song_bpm), int(game_fps))
    bar_pos = (1920 // 2, 200 // 4)
    song_progress = 0
    song_start_time = -1
    distributor = Distributor(stage_speed, offset, screen, int(song_bpm), request_list, int(game_fps), beat_line_request = True)
    return distributor, verifier


def draw_tiles(screen, nodes_on_screen, stage_speed, dt):
    for tile in nodes_on_screen:
        tile.draw(screen)
        tile.move(stage_speed, dt)
    



        

def main ():
    pygame.init()
    mixer.init()
    pygame.display.set_caption("Rhythm Game")
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()
    dt = 0
    resolution = (1920, 1080)
    screen = pygame.display.set_mode(resolution)
    pygame.FULLSCREEN
    keys = [Key(660, 950, (233, 193, 247), (139, 73, 163), pygame.K_a),
            Key(860, 950, (171, 167, 242), (73, 69, 163), pygame.K_s),
            Key(1060, 950, (171, 232, 245), (67, 145, 161), pygame.K_k),
            Key(1260, 950, (182, 250, 216), (60, 150, 104), pygame.K_l)]
    map_builder_list = [Map_Test()]
    update_map(map_builder_list)
    distributor, verifier = initialize_map('map_test', 100,screen)
    tile_requests = distributor.read_tile_request()
    print(tile_requests)
    nodes_on_screen = []
    #holds_on_screen = []
    beat_lines = []
    tiles_off_screen = []
    create_tiles = pygame.USEREVENT
    running = True
    score = 0
    song_bpm = 162
    mpb = int(((1000 * 60 / song_bpm)))
    pygame.mixer.music.load("speed_lvl.mp3")
    pygame.mixer.music.play()
    song_start = pygame.time.get_ticks()
    
    while running:
        pygame.mixer.music.set_endevent(pygame.K_ESCAPE)
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                '''  
                if event.type == create_tiles:
                    if tile_requests != []:
                        current_request = tile_requests[0]
                        nodes_to_add = current_request[1]
                        nodes_on_screen.append(nodes_to_add)
                        tile_requests.remove(current_request)
                        draw_tiles(screen, nodes_on_screen, 75, dt)
                    
                    #holds_to_add = current_request[2]
                    for node in nodes_to_add:
                        nodes_on_screen.append(node)
                    #for hold in holds_to_add:
                        #holds_on_screen.append(hold)
                '''
                    
                    
        k = pygame.key.get_pressed()
        pygame.mixer.music.set_endevent(pygame.K_ESCAPE)
        screen.fill((0, 0, 0))
        for key in keys:
            if k[key.key]:
                key.draw(screen, 1)
            if not k[key.key]:
                key.draw(screen, 2)
                
        song_time = abs(start_time - pygame.time.get_ticks())
        print(song_time)
        
        if not tile_requests == []:
            current_request = tile_requests[0]
            current_request_deploy_time = int(current_request[0])
            if (current_request_deploy_time -100) <= song_time - distributor.offset:
                deploy_buffer = int(abs(song_time - distributor.offset - current_request_deploy_time -100))
                pygame.time.set_timer(create_tiles, deploy_buffer)
                if event.type == create_tiles:
                    nodes_to_add = current_request[1]
                    
                    for node in nodes_to_add:
                        nodes_on_screen.append(node)
                                    
                
            if song_time - distributor.offset >= current_request_deploy_time:
                tile_requests.remove(current_request)
                 
    
        draw_tiles(screen, nodes_on_screen, 80, dt)

        verifier.node_check(nodes_on_screen, k)
        pygame.display.flip()
        dt = clock.tick(12)
    print((verifier.score*100)//1)    
    pygame.quit()


if __name__ == "__main__":
    main()