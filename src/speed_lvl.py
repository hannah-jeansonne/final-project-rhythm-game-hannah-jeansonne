from beat_map import *

class Speed():
    def __init__(self):
        self.song_name = 'speed_lvl'

    def build_map(self, path):

        ##################################### fill in
        song_length = 8 * 1000
        song_bpm = 162 // 2
        song_mpb = ((1000 * 60 // song_bpm))
        song_difficulty = 1
        number_of_nodes = 0
        total_points = 0
        recommended_fps = 60

        song_offset = 500
        ####################################

        with open(path, "w") as f:
            f.write('%d,%d,%d,%d,%d\n' % (song_length, song_bpm, song_difficulty, number_of_nodes,recommended_fps))

            ################################## fill in
            beat_pos = 0

            #pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            #beat_pos += song_mpb
            #f.write(pattern)

            pattern = write_multi_tiles('N___', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_N__', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('__N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)


            pattern = write_multi_tiles('___N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('___N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('__N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_N__', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_N__', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('__N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('___N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)


            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//3
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += 2 * song_mpb//3 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_NN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//3
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += 2 * song_mpb//3 + 1
            f.write(pattern)

            pattern = write_multi_tiles('_N_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('N_N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_N_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//3
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += 2 * song_mpb//3 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_NN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//3
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += 2 * song_mpb//3 + 1
            f.write(pattern)

            pattern = write_multi_tiles('_NN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('N___', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('_N__', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4 
            f.write(pattern)

            pattern = write_multi_tiles('__N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('___N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4 +1
            f.write(pattern)

            pattern = write_multi_tiles('___N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('__N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('_N__', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('N___', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4 + 1
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_NNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('N_NN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern) 

            pattern = write_multi_tiles('NN_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern) 

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NN_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern) 

            pattern = write_multi_tiles('N_NN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern) 

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_NNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('N_NN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern) 

            pattern = write_multi_tiles('NN_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern) 

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('_NNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += 2 * song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_NN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_NN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N_N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_N_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('NNN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_NNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N_N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_N_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N_N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_NN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N__N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_NN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N_N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_N_N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('NNN_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//2
            f.write(pattern)

            pattern = write_multi_tiles('_NNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += 2 * song_mpb//2 + 1
            f.write(pattern)

            pattern = write_multi_tiles('N___', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('_N__', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('__N_', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)


            pattern = write_multi_tiles('___N', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)

            pattern = write_multi_tiles('NNNN', beat_pos, ['1/','1/','1/','1/'])
            beat_pos += song_mpb//4
            f.write(pattern)


            ##################################


