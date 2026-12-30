"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: compressor, door-seal, fridge-body, frost, laminate, metal-bar,
metal-fastener, metal-sheet, plastic, powder-coat, power-cord, wire-shelf and zinc-plated-steel.
Change sizes and where things go in mini_fridge.py. Don't edit the .blend files by hand.
"""
import bmesh, bpy, importlib, json, os, sys
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import live
import mini_fridge as model
NAME = model.NAME; BESIDE = os.path.dirname(os.path.dirname(HERE))
turn = lambda degrees: degrees * 3.14159265 / 180
READY = {'Mini fridge': {}, 'Mini fridge open': {'Door open': turn(112), 'Ice box door open': turn(75)}, 'Mini fridge white': {'Colour': 1, 'Hinge side': 1, 'Can dispenser': 0}, 'Mini fridge silver': {'Colour': 2}, 'Mini fridge woodgrain': {'Colour': 3, 'Wear': .5}, 'Mini fridge cube': {'Width': .4445, 'Depth': .4826, 'Height': .495, 'Can dispenser': 0, 'Shelves': 1, 'Coil on the back': 0}}   # file: settings that differ


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; return s


def materials(level):   # linked, so the pictures are only stored once
    got = {}
    for path, names in model.MATERIALS.items():
        end = {'Hero': '', 'Standard': ' - 4K', 'Background': ' - 1K'}[level]; end = end if os.path.exists(os.path.join(BESIDE, path + end + '.blend')) else ''; got |= load(path + end, 'materials', names, True)
    return got


SHAPES = {}   # the curves that turned pieces follow
def groups(mats):
    got = {}
    for path, names in model.GROUPS.items(): got |= load(path, 'node_groups', names, True)
    SHAPES.clear(); [SHAPES.update(load(path, 'objects', names, True)) for path, names in model.OUTLINES.items()]
    got |= {o.name: o for o in model.own_groups(got, mats)}
    return got


def modifier(o, group, **k):
    md = o.modifiers.new(group.name, 'NODES'); md.node_group = group; ids = {s.name: s.identifier for s in group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items():
        i = ids[n.replace('_', ' ')]; getattr(md.properties.inputs, i).value = SHAPES[v] if n == 'Outline' else live.number(v)
        if ROOT and isinstance(v, live.Live): live.drive(o, f'modifiers["{md.name}"].properties.inputs.{i}.value', -1, v, ROOT)


ROOT = None   # the control object, in the adjustable file only
spot = lambda p: (p.matrix, p.live) if hasattr(p, 'live') else (p, (0., 0., 0.))


def settle(o, at, up):   # keeps a piece in the right place when the sizes change
    for i, (a, b) in enumerate(zip(at, up)):
        v = a - b
        if ROOT and isinstance(v, live.Live): live.drive(o, 'location', i, v, ROOT)


def assemble(s, level, m, g, adjustable=False):
    global ROOT
    col = bpy.data.collections.new(NAME); s.collection.children.link(col); mid = bpy.data.objects.new(NAME, None); mid.empty_display_type = 'PLAIN_AXES'; mid.empty_display_size = .3; col.objects.link(mid); shared = {}; ROOT = mid if adjustable else None; skip = set()
    if adjustable: live.add_controls(mid); w = bpy.data.objects.new(f'{NAME}, workings', None); w.empty_display_size = .01; col.objects.link(w); w.parent = mid; w.hide_set(True); live.add_workings(w, mid)
    todo = model.pieces(); hidden = {p['name'] for p in todo if 'show' in p and not live.number(p['show'])}; hidden |= {c for p in todo if p['name'] in hidden for c in p.get('cut', ())}
    todo = [p for p in todo if adjustable or p['name'] not in hidden]
    holders = {}
    for name, at, path, i, v in model.MOVING:   # pieces that move together hang from one of these
        h = bpy.data.objects.new(f'{NAME}, {name}', None); h.empty_display_size = .1; col.objects.link(h); h.parent = mid; h.matrix_local = at.matrix; settle(h, at.live, (0., 0., 0.)); getattr(h, path)[i] = live.number(v); holders[name] = (h, at.live)
        if adjustable: live.drive(h, path, i, v, mid)
    for p in todo:
        o = bpy.data.objects.new(f'{NAME}, {p["name"]}', bpy.data.meshes.new(f'{NAME} {p["name"]}')); col.objects.link(o); here, where = spot(p['at']); holder, base = holders.get(p.get('on'), (mid, (0., 0., 0.))); o.parent = holder; o.matrix_local = here; o.location = [live.number(a - b) for a, b in zip(where, base)]; settle(o, where, base); k = dict(p['set']); cutter = p['group'] == 'Hole row'
        if not cutter: k['Detail'] = level
        modifier(o, g[p['group']], **k, **{a: m[b] for a, b in p['mat'].items()})
        [modifier(o, g[e], **w) for e, w in p.get('then', ())]
        if cutter: o.hide_render = True; o.display_type = 'WIRE'; o.hide_set(True)
        elif adjustable: [live.drive(o, a, -1, 1 - p.get('show', 1) * live.SHOWN, mid) for a in ('hide_render', 'hide_viewport')]
        shared[o.name] = None if p.get('cut') else (p['group'], str(sorted(k.items(), key=lambda a: a[0])), str(p['mat']))
    for p in todo:
        o = bpy.data.objects[f'{NAME}, {p["name"]}']
        for c in p.get('cut', ()):
            if level != 'Background': b = o.modifiers.new(c.capitalize(), 'BOOLEAN'); b.object = bpy.data.objects[f'{NAME}, {c}']; b.solver = 'EXACT'; b.material_mode = 'TRANSFER'
    return col, shared


def bake(o):   # swaps an object for the mesh its modifiers make
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.name = o.data.name + ' mesh'
    bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True); bm.free()
    if gaps or vol <= 0 or not len(me.polygons): sys.exit(f'{o.name} is not a closed surface: {gaps} gaps')
    used = sorted({f.material_index for f in me.polygons})
    if any(i >= len(me.materials) or not me.materials[i] for i in used): sys.exit(f'{o.name} has faces with no material')
    keep = []; [keep.append(me.materials[i]) for i in used if me.materials[i] not in keep]; to = {i: keep.index(me.materials[i]) for i in used}; idx = [to[f.material_index] for f in me.polygons]; me.materials.clear(); [me.materials.append(x) for x in keep]; me.polygons.foreach_set('material_index', idx); return me


def save(name): bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def reuse(me, group, level, title):   # links to the same shape if a part's repository or an earlier file here has it
    files = [os.path.join(OUT, f'{x} - {level}.blend') for x in list(READY)[:list(READY).index(title)]] + [os.path.join(BESIDE, f'{path} - {level}.blend') for path, names in model.GROUPS.items() if group in names]; got = live.twin(me, files)
    if not got: return me, None
    bpy.data.meshes.remove(me); return got


def tidy(): [bpy.data.materials.remove(x) for x in list(bpy.data.materials) if not x.library]


def start(k): os.environ['FRIDGE'] = json.dumps(k); importlib.reload(live); importlib.reload(model)


wanted = os.environ.get('LEVELS', 'Master Hero Standard Background').split()
if 'Master' in wanted: start({}); s = fresh(); mats = materials('Standard'); col, _ = assemble(s, 'Standard', mats, groups(mats), True); col.asset_mark(); bpy.context.view_layer.update(); wrong = [(o.name, f.data_path) for o in bpy.data.objects if o.animation_data for f in o.animation_data.drivers if not f.driver.is_valid or not f.driver.is_simple_expression]; sys.exit(f'Broken controls: {wrong}') if wrong else None; tidy(); save(NAME); print('BUILT', NAME, len(col.objects), 'objects')   # every piece keeps its own settings
for level in [v for v in ('Hero', 'Standard', 'Background') if v in wanted]:   # the light ones: fixed shapes
    for title, k in READY.items():
        if os.environ.get('ONLY', title) != title: continue
        start(k); s = fresh(); mats = materials(level); col, shared = assemble(s, level, mats, groups(mats)); col.name = title; bpy.context.view_layer.update(); made = {}; swaps = []
        for o in [o for o in col.objects if o.type == 'MESH' and o.display_type != 'WIRE']:   # identical pieces share one mesh
            same = shared[o.name] or o.name
            if same not in made: made[same] = reuse(bake(o), o.modifiers[0].node_group.name, level, title)
            swaps.append((o, made[same]))
        for o, (me, own) in swaps: old = o.data; o.modifiers.clear(); live.wear_mesh(o, me, own); bpy.data.meshes.remove(old) if not old.users else None
        [bpy.data.objects.remove(o) for o in [o for o in col.objects if o.type == 'MESH' and o.display_type == 'WIRE']]
        for x in [x for x in bpy.data.node_groups if not x.library]: bpy.data.node_groups.remove(x)
        tidy(); live.drop_unused(); col.asset_mark(); mesh = [o for o in col.objects if o.type == 'MESH']; print('BUILT', level, title, '|', len(mesh), 'pieces,', len({o.data.name for o in mesh}), 'different shapes,', len({o.data for o in mesh if not o.data.library}), 'of them stored here'); save(f'{title} - {level}')
