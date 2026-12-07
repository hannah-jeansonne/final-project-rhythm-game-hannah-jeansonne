import pygame
import os, sys


def invalid(statement):
    print(statement)
    raise ValueError

def write_multi_tiles(pattern, beat_pos, info):
    multi_tile_info = f"{pattern}, {beat_pos}"
    for i in range(4):
        tile_data = ','
        tile_info = info[i].split('/')
        if pattern[i] == '_':
            pass
        elif pattern[i] == 'N':
            if len(tile_info) == 1:
                info[i] += '/'
            tile_data += info[i]
            '''
        elif pattern[i] == 'H':
            if len(tile_info) == 2:
                info[i] += '/'
            tile_data += info[i]
            '''
        else:
            raise ValueError("Invalid pattern given")
        multi_tile_info += tile_data
    return multi_tile_info + '\n'

def basic_strike(pos, line, point, special = ''):
    multi_line_pattern = ''
    info = []
    for i in range(1, 5):
        if i == line:
            multi_line_pattern += 'N'
            info.append('%d/%s'%(point, special))
        else:
            multi_line_pattern += '_'

    return write_multi_tiles(multi_line_pattern, pos, info)
'''
def basic_hold(pos, line, point, length, special = ''):
    multi_line_pattern = ''
    info = []
    for i in range(1,5):
        if i == line:
            multi_line_pattern += 'H'
            info.append('%d/%d/%s'%(point, length, special))
        else:
            multi_line_pattern += '_'

    return write_multi_tiles(multi_line_pattern, pos, info)
'''


update_map_flag = False



def write_map(song_name, instance):
    path = song_name + '.txt'

    build_method = getattr(instance, instance.__class__.build_map.__name__)
    if build_method:
        build_method(path)
    print("Map updated: %s"%song_name)
'''
    if update_map_flag:
        for cb in map_builder_list:
            write_map(cb.song_name, cb)
'''
def update_map(map_list):
    for cb in map_list:
        write_map(cb.song_name, cb)


def get_map_info(song_name):
    path = song_name + '.txt'
    with open(path, "r") as map:
        lines = map.readlines()
        first_line = lines[0]
        first_line.rstrip()
        first_line = first_line.split(',')
        song_length = int(first_line[0])
        song_bpm = int(first_line[1])
        song_difficulty = int(first_line[2])
        total_points = int(first_line[3])
        recommended_fps = int(first_line[4])
    return song_bpm, song_length, song_difficulty, total_points, recommended_fps

def get_map(song_name):
    path = song_name + '.txt'
    request = []
    with open(path, "r") as map:
        lines = map.readlines()
        lines = lines[:]
        for line in lines:
            line.rstrip()
            data = line.split(',')
            request.append(data)
    return request
