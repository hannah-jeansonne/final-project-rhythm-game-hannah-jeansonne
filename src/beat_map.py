import pygame
import os, sys
from chart_test import *

def invalid(statement):
    print(statement)
    raise ValueError

def write_multi_tiles(pattern, beat_pos, info):
    multi_tile_info = "%s,%d"%(pattern, beat_pos)
    for i in range(4):
        tile_data = ','
        tile_info = info[i].split('/')
        if pattern[i] == '_':
            pass
        elif pattern[i] == 'N':
            if len(tile_info) == 1:
                info[i] += '/'
            tile_data += info[i]
        elif pattern[i] == 'H':
            if len(tile_info) == 2:
                info[i] += '/'
        else:
            raise ValueError("Invalid pattern given")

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



update_chart_flag = False
chart_builder_list = [Chart_Test()]


def write_chart(song_name, instance):
    path = song_name + '.txt'

    build_method = getattr(instance, instance.__class__.build_chart.__name__)
    if build_method:
        build_method(full_path)
    print("Chart updated: %s"%song_name)

    if update_chart_flag:
        for cb in chart_builder_list:
            write_chart(cb.song_name, cb)

def update_chart():
    for cb in chart_builder_list:
        write_chart(cb.song_name, cb)
