"""Builds the node group that changes the colours of the finished fridge. Imported by mini_fridge.py."""
import bpy


def build(name, mats, jobs):   # jobs: a control, and the names it chooses between. The first name is the one that gets swapped
    g = bpy.data.node_groups.new(name, 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    for sock, top in dict((s, len(n) - 1) for s, n in jobs).items(): s = I.new_socket(sock, in_out='INPUT', socket_type='NodeSocketInt'); s.min_value, s.max_value = 0, top
    start, end = g.nodes.new('NodeGroupInput'), g.nodes.new('NodeGroupOutput'); start.location, end.location = (-400, 0), (500 * len(jobs), 0); geo = start.outputs['Geometry']; link = g.links.new; swaps = []
    for i, (sock, names) in enumerate(jobs):
        s = g.nodes.new('GeometryNodeMaterialSelection'); s.inputs[0].default_value = mats[names[0]]; n = g.nodes.new('GeometryNodeIndexSwitch'); n.data_type = 'MATERIAL'; [n.index_switch_items.new() for _ in names[2:]]; link(start.outputs[sock], n.inputs[0]); s.location, n.location = (0, -300 * i - 200), (0, -300 * i - 320)
        for k, m in enumerate(names): n.inputs[k + 1].default_value = mats[m]
        swaps.append((s.outputs[0], n.outputs[0]))
    for i, (sel, mat) in enumerate(swaps): n = g.nodes.new('GeometryNodeSetMaterial'); n.location = (400 + 220 * i, 0); link(geo, n.inputs['Geometry']); link(sel, n.inputs['Selection']); link(mat, n.inputs['Material']); geo = n.outputs[0]
    link(geo, end.inputs[0]); return g
