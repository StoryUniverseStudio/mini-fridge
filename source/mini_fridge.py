"""Where every piece of the fridge goes. Imported by build.py. Sizes are in metres. The fridge stands on Z = 0, and its front faces -Y."""
import json, math, os
import live
from live import Live, choose, derive, frame, least, most, number, when_less, whole
NAME = 'Mini fridge'; START = json.loads(os.environ.get('FRIDGE', '{}'))   # other starting settings, for the ready-made files
def control(name, letter, value, *a, **k): return live.control(name, letter, START.get(name, value), *a, **k)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK, FRONT, DOWN = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
WIDE = control('Width', 'W', .473, .42, .60); DEEP = control('Depth', 'D', .498, .47, .65, tip='With the door, and the coil on the back'); HIGH = control('Height', 'H', .641, .49, .90)
SIDE = control('Hinge side', 'B', 0, 0, 1, 'NONE', '0 has its hinges on the left, 1 on the right'); SWING = control('Door open', 'Q', 0., 0., math.radians(150), 'ANGLE'); FLAP = control('Ice box door open', 'P', 0., 0., math.radians(80), 'ANGLE', 'Only when the big door is open far enough')
CANS = control('Can dispenser', 'C', 1, 0, 1, 'NONE', 'A slot for cans in the door. 0 has wide racks'); SHELVES = control('Shelves', 'N', 2, 0, 2, 'NONE'); LEVELS = [control(f'Shelf {i + 1} position', f'K{i + 1}', v, 1, 9, 'NONE', 'Counted from the bottom') for i, v in enumerate((1, 4))]
COIL = control('Coil on the back', 'J', 1, 0, 1, 'NONE', '0 has a flat back'); CORD = control('Power cord', 'E', 1, 0, 2, 'NONE', '0 none, 1 lying on the floor, 2 plugged into a wall socket'); REACH = control('Cord reach', 'M', .50, .25, 1.5, tip='Sideways to the plug'); WALL = control('Wall', 'V', .09, .07, .60, tip='From the back of the cabinet to the wall'); SOCKET = control('Socket height', 'U', .35, .20, 1.2)
FROST = control('Frost', 'I', .6, 0., 1., 'FACTOR', 'On the ice box'); DIAL = control('Cold control', 'G', .6, 0., 1., 'FACTOR')
COLOUR = control('Colour', 'F', 0, 0, 3, 'NONE', '0 black, 1 white, 2 black with a silver door, 3 brown with a woodgrain door'); WEAR = control('Wear', 'A', .3, 0., 1., 'FACTOR', 'Knocks and rubbed edges')
CASES = ('Black textured powder coat', 'White powder coat', 'Black textured powder coat', 'Brown powder coat'); FACES = ('Black powder coat', 'White powder coat', 'Silver powder coat', 'Brown oak laminate'); TRIMS = ('Black textured plastic', 'White plastic', 'Black textured plastic', 'Black textured plastic')
LINER, INSIDE, RUBBER, ZINC, DARK = 'White textured plastic', 'White powder coat', 'Black soft plastic', 'Zinc-plated steel', 'Black powder coat'; SEALS = ('Black soft plastic', 'White soft plastic', 'Black soft plastic', 'Black soft plastic')
MATERIALS = {'powder-coat/Powder coat': ['Black textured powder coat', 'White powder coat', 'Silver powder coat', 'Brown powder coat', 'Black powder coat'], 'plastic/Plastic': ['White textured plastic', 'White plastic', 'Black textured plastic', 'Black soft plastic', 'White soft plastic'], 'laminate/Laminate': ['Brown oak laminate'], 'frost/Frost': ['Frost'], 'zinc-plated-steel/Zinc-plated steel': [ZINC]}
GROUPS = {'fridge-body/Fridge body': ['Fridge body'], 'wire-shelf/Wire shelf': ['Wire shelf'], 'door-seal/Door seal': ['Door seal'], 'compressor/Compressor': ['Compressor'], 'power-cord/Power cord': ['Power cord'], 'metal-sheet/Metal sheet': ['Metal sheet'], 'metal-bar/Metal bar': ['Metal bar'], 'metal-fastener/Metal fastener': ['Metal fastener']}
OUTLINES = {}
FOOT, THICK, GAP, INSET, STEP, BAY = .014, .032, .010, .040, .160, .150   # the feet, the door, the space its seal fills, the walls, and the space for the compressor: its height and depth
FACE = derive('CF', THICK + GAP + .001 - DEEP / 2); CASE_D = derive('CD', DEEP - THICK - GAP - .001 - when_less(COIL, 1, .002, .028)); CASE_H = derive('CH', HIGH - FOOT); REAR = derive('RY', FACE + CASE_D)   # the front of the cabinet, its depth and height, and its back
ICE_H = derive('IH', least(.105, CASE_H * .167)); TRAY = derive('TZ', CASE_H - INSET - .038 - ICE_H); FIRST, NEXT = STEP + INSET + .025, .045; LEDGES = derive('LN', most(0, whole((TRAY - .080 - FIRST) / NEXT + .5)))   # the bottom of the drip tray, and the shelf ledges below it
HAND = derive('HS', when_less(SIDE, 1, -1., 1.)); PINX = derive('PX', (WIDE / 2 - .012) * HAND); PINY = derive('PY', FACE - GAP - THICK / 2)
INNER = derive('IW', WIDE - INSET * 2); ICE_D = derive('ID', least(.270, CASE_D - .155)); ICEX = derive('IX', (INNER / 2 - .019) * HAND); ICEY = derive('IY', FACE + CASE_D - .045 - .012 - ICE_D - .0095); LITTLE = derive('IA', least(FLAP, most(0, SWING * 1.6 - 1.4)))   # the little door can't open into the big one
MOVING = [('door pivot', frame(X, Y, (PINX, PINY, 0.)), 'rotation_euler', 2, SWING * HAND), ('ice box door pivot', frame(X, Y, (ICEX, ICEY, 0.)), 'rotation_euler', 2, LITTLE * HAND)]
FINISH = {'Colour': COLOUR}


def metal(name, group, x, y, at, seed, mat, **k): return dict(name=name, group=group, set=dict(k, Seed=seed, Edge_wear=WEAR), mat={'Metal': mat}, at=frame(x, y, at))
def disc(name, x, y, at, seed, size, high, mat, **k): return dict(metal(name, 'Metal fastener', x, y, at, seed, mat, Length=.010, Shaft_width=.004, Shaft_shape='Round', Taper=0., End_1='Flat', Size_1=size, Height_1=high, End_2='None', Unevenness=0., Hammer_marks=0., Pitting=0.), **k)
def plate(name, long, wide, thick, x, y, at, seed, mat, **k): return metal(name, 'Metal sheet', x, y, at, seed, mat, Length=long, Width=wide, Thickness=thick, End_1='Square', End_2='Square', Unevenness=0., Hammer_marks=0., Pitting=0., **k)
def rod(name, long, thick, x, y, at, seed, mat): return metal(name, 'Metal bar', x, y, at, seed, mat, Shape='Straight', Length=long, Bar_width=thick, Section='Round', End_1='Cut', End_2='Cut', Unevenness=0., Hammer_marks=0., Pitting=0.)
def body(name, part, seed, **k): return dict(dict(name=name, group='Fridge body', set=dict(Part=part, Width=WIDE, Depth=CASE_D, Height=CASE_H, Wall=INSET, Step_height=STEP, Step_depth=BAY, Door_thickness=THICK, Door_gap=GAP, Can_dispenser=CANS, Right=SIDE, First_ledge=FIRST, Ledge_spacing=NEXT, Ledges=LEDGES, Ice_box_height=ICE_H, Ice_box_depth=ICE_D, Frost=FROST, Dial=DIAL, Seed=seed, Edge_wear=WEAR), mat={'Case': CASES[0], 'Door face': FACES[0], 'Trim': TRIMS[0], 'Liner': LINER, 'Metal': ZINC, 'Ice': 'Frost'}, at=frame(X, Y, (0, FACE, FOOT)), then=[('Fridge finish', FINISH)]), **k)


def pieces():
    # the cabinet and what's fixed inside it, then the door with its seal
    out = [body('cabinet', 'Cabinet', 1), body('ice box', 'Ice box', 2), body('drip tray', 'Drip tray', 3), body('cold control', 'Cold control', 4), body('ice box door', 'Ice box door', 5, on='ice box door pivot'), body('door', 'Door', 6, on='door pivot')]
    out.append(dict(name='door seal', group='Door seal', set=dict(Width=WIDE - .030, Height=CASE_H - .030, Seal_width=.016, Thickness=GAP - .0015, Seed=7, Edge_wear=WEAR, Dirt=WEAR), mat={'Rubber': SEALS[0]}, at=frame(X, Y, (0, FACE - GAP, FOOT + CASE_H / 2)), on='door pivot', then=[('Fridge finish', FINISH)]))
    for i in range(2):
        up = least(LEVELS[i], LEDGES) if i == 0 else least(most(LEVELS[1], LEVELS[0] + 1), LEDGES); long = CASE_D - .045 - .004 - .082; fits = when_less(LEDGES, i + 1, 0, 1); out.append(dict(metal(f'shelf {i + 1}', 'Wire shelf', X, Y, (0, FACE + .082 + long / 2, FOOT + FIRST + NEXT * (up - 1) + .0028), 8 + i, INSIDE, Shape='Shelf', Width=INNER - .006, Depth=long, Wire_width=.003, Frame_width=.005, Spacing=.020, Cross_bars=2, Front_lip=0.), show=choose(i, SHELVES, 1, 0) * fits))
    # hinges: a steel plate above the door and one below, each with a pin
    for n, z, flat, seed in (('top', FOOT + CASE_H + .0002, 1, 20), ('bottom', FOOT - .0022, 0, 24)):
        out.append(plate(f'{n} hinge plate', .074, .024, .002, Y, BACK, (PINX, PINY + .025, z), seed, ZINC, Holes=0, Edge_radius=.0006))
        if flat: out += [disc(f'top hinge screw {k + 1}', X, Y, (PINX, FACE + y, z + .002), seed + 1 + k, .0085, .0022, ZINC) for k, y in enumerate((.010, .026))] + [disc('top hinge pin', X, Y, (PINX, PINY, z + .002), seed + 3, .009, .0028, ZINC)]
    for s, a in ((-1, 'left'), (1, 'right')):
        for y, b in ((FACE + .075, 'front'), (REAR - .165, 'back')): out.append(disc(f'{a} {b} foot', X, FRONT, ((WIDE / 2 - .045) * s, y, FOOT), 30, .030, FOOT, RUBBER))
    # the back: a compressor on a plate, and the coil that gives off the heat
    mid = REAR - .072; out.append(plate('compressor plate', WIDE - .013, .146, .0016, X, Y, (0, REAR - .075, FOOT + .0004), 33, DARK, Holes=0, Edge_radius=.0005))
    out.append(dict(name='compressor', group='Compressor', set=dict(Width=.150, Depth=.115, Height=.132, Pipes=.102, Seed=34, Edge_wear=WEAR, Dust=.4 + WEAR * .6), mat={'Case': DARK, 'Rubber': RUBBER, 'Plastic': 'Black textured plastic', 'Pipe': ZINC}, at=frame(X, Y, (.020, mid, FOOT + .002))))
    tall = CASE_H - STEP - .040; there = FOOT + STEP + .022 + tall / 2; cy = REAR + .0165; out.append(dict(metal('coil', 'Wire shelf', X, Y, (0, cy, there), 35, DARK, Shape='Coil', Width=WIDE - .050, Depth=tall, Wire_width=.0015, Frame_width=.0048, Spacing=.012, Pipe_spacing=.050), show=COIL))
    runs = whole((tall - .0048) / .050); last = when_less(runs / 2 - whole(runs / 2 - .25), .25, 1., -1.)
    for n, x, z in (('top', -1., there + tall / 2 - .0024), ('bottom', last, there - tall / 2 + .0024)): out.append(dict(rod(f'coil pipe, {n}', .024, .0048, FRONT, X, ((WIDE / 2 - .0268) * x, REAR + .0070, z), 36, DARK), show=COIL))
    for s, a in ((-1, 'left'), (1, 'right')):
        for up, b in ((.12, 'low'), (.88, 'high')): out.append(dict(disc(f'coil holder, {a} {b}', X, DOWN, ((WIDE / 2 - .110) * s, REAR + .0008, there + tall * (up - .5)), 37, .012, .0112, 'Black textured plastic'), show=COIL))
    out.append(dict(disc('cord collar', X, DOWN, (WIDE / 2 - .040, REAR + .0002, FOOT + STEP + .010), 39, .013, .012, 'Black textured plastic'), show=when_less(CORD, 1, 0, 1)))
    for n, route, k in (('on the floor', 'Floor', 1), ('to a socket', 'Socket', 2)): out.append(dict(name=f'power cord {n}', group='Power cord', set=dict(Route=route, Plug='Flat', Drop=FOOT + STEP + .010, Reach=REACH, Wall=WALL - .008, Socket_height=SOCKET, Thickness=.0068, Slack=.5, Seed=40, Edge_wear=WEAR), mat={'Cover': RUBBER, 'Metal': ZINC}, at=frame(X, Y, (WIDE / 2 - .040, REAR + .008, FOOT + STEP + .010)), show=when_less(abs(CORD - k), .5, 1, 0)))
    return out


def own_groups(got, mats):
    import finish; return [finish.build('Fridge finish', mats, [('Colour', CASES), ('Colour', FACES), ('Colour', TRIMS), ('Colour', SEALS)])]
