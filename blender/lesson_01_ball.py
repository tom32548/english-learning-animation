# Blender Python prototype — Lesson 01: BALL
# Run inside Blender: Scripting workspace > Open > Run Script.
# Tested design target: Blender 3.6+ / 4.x. Creates a simple stylized 3D blocking animatic.
# This is a first motion prototype, not the final character-matched production.

import bpy
import math
from mathutils import Vector

# ---------- Reset ----------
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    pass

scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 600
scene.render.fps = 24
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
# Blender 5.0-compatible first pass: render an image sequence (PNG).
# We will combine the PNG frames with narration into MP4 in a later step.
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = '//ball_lesson/frame_'
scene.world.color = (0.12, 0.12, 0.12)

def material(name, color, roughness=0.72):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*color, 1)
    mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = roughness
    return mat

red = material('Boy shirt - warm red', (0.78, 0.08, 0.06))
blue = material('Girl dress - sky blue', (0.10, 0.42, 0.82))
skin = material('Warm skin', (0.88, 0.57, 0.37))
hair = material('Dark brown hair', (0.12, 0.055, 0.025))
black = material('Eyes and shoes', (0.025, 0.02, 0.02))
white = material('White', (0.96, 0.94, 0.86))
green = material('Grass', (0.20, 0.48, 0.22))
yellow = material('Ball yellow', (1.0, 0.68, 0.05))
orange = material('Ball orange', (0.98, 0.24, 0.035))
teal = material('Ball teal', (0.02, 0.55, 0.62))

def uv(name, loc, scale, mat, segments=24, rings=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.shade_smooth()
    if mat: obj.data.materials.append(mat)
    return obj

def cylinder_between(name, a, b, radius, mat):
    mid = (Vector(a) + Vector(b)) / 2
    direction = Vector(b) - Vector(a)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius, depth=direction.length, location=mid)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_mode = 'QUATERNION'
    obj.rotation_quaternion = direction.to_track_quat('Z', 'Y')
    if mat: obj.data.materials.append(mat)
    bevel = obj.modifiers.new('Soft rounded edges', 'BEVEL')
    bevel.width = 0.08
    bevel.segments = 3
    obj.modifiers.new('Weighted corner normals', 'WEIGHTED_NORMAL')
    return obj

def text_obj(body, name, loc, size, mat):
    curve = bpy.data.curves.new(name, 'FONT')
    curve.body = body
    curve.size = size
    curve.extrude = 0.006
    obj = bpy.data.objects.new(name, curve)
    scene.collection.objects.link(obj)
    obj.location = loc
    obj.data.materials.append(mat)
    return obj

# ---------- Environment ----------
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.08))
ground = bpy.context.object
ground.name = 'Simple picnic meadow'
ground.data.materials.append(green)

# Picnic blanket
blanket_mat = material('Picnic blanket - cream', (0.94, 0.77, 0.53))
bpy.ops.mesh.primitive_plane_add(size=3.2, location=(0.0, 0.3, -0.015))
blanket = bpy.context.object
blanket.name = 'Picnic blanket'
blanket.scale = (1.0, 0.72, 1.0)
blanket.data.materials.append(blanket_mat)

# ---------- Boy teacher (left) ----------
# Character is assembled from simple shapes so it can be replaced by approved final artwork/rig later.
boy_head = uv('Boy head', (-1.55, 0.0, 2.15), (0.48, 0.42, 0.53), skin)
boy_hair = uv('Boy hair cap', (-1.58, 0.02, 2.52), (0.49, 0.43, 0.27), hair)
boy_body = uv('Boy red shirt body', (-1.55, 0.02, 1.28), (0.48, 0.30, 0.68), red)
boy_body.rotation_euler[1] = -0.08
uv('Boy left eye', (-1.72, -0.385, 2.22), (0.045, 0.035, 0.065), black)
uv('Boy right eye', (-1.38, -0.385, 2.22), (0.045, 0.035, 0.065), black)
uv('Boy smile', (-1.55, -0.408, 2.02), (0.105, 0.025, 0.035), orange)
cylinder_between('Boy left leg', (-1.78, 0.04, 0.78), (-1.84, -0.02, 0.20), 0.13, blue)
cylinder_between('Boy right leg', (-1.32, 0.04, 0.78), (-1.25, -0.02, 0.20), 0.13, blue)
uv('Boy left shoe', (-1.87, -0.13, 0.14), (0.22, 0.30, 0.12), black)
uv('Boy right shoe', (-1.23, -0.13, 0.14), (0.22, 0.30, 0.12), black)
boy_point_arm = cylinder_between('Boy pointing arm - animated', (-1.18, -0.02, 1.62), (-0.63, -0.10, 1.43), 0.12, red)
boy_hand = uv('Boy pointing hand', (-0.63, -0.10, 1.43), (0.14, 0.13, 0.13), skin)
boy_other_arm = cylinder_between('Boy other arm', (-1.92, 0.02, 1.62), (-2.18, -0.08, 1.25), 0.12, red)

# ---------- Girl learner (right) ----------
girl_head = uv('Girl head', (1.55, 0.0, 2.12), (0.46, 0.40, 0.51), skin)
girl_hair = uv('Girl hair', (1.55, 0.02, 2.48), (0.49, 0.43, 0.28), hair)
girl_body = uv('Girl blue dress body', (1.55, 0.02, 1.28), (0.49, 0.32, 0.67), blue)
uv('Girl left eye', (1.39, -0.37, 2.18), (0.043, 0.032, 0.06), black)
uv('Girl right eye', (1.70, -0.37, 2.18), (0.043, 0.032, 0.06), black)
uv('Girl smile', (1.55, -0.395, 1.99), (0.10, 0.025, 0.035), orange)
cylinder_between('Girl left leg', (1.34, 0.02, 0.78), (1.30, -0.03, 0.20), 0.12, skin)
cylinder_between('Girl right leg', (1.76, 0.02, 0.78), (1.82, -0.03, 0.20), 0.12, skin)
uv('Girl left shoe', (1.29, -0.13, 0.14), (0.20, 0.27, 0.11), black)
uv('Girl right shoe', (1.84, -0.13, 0.14), (0.20, 0.27, 0.11), black)
girl_arm = cylinder_between('Girl pointing arm - animated', (1.18, -0.02, 1.60), (0.85, -0.12, 1.42), 0.11, blue)
girl_hand = uv('Girl hand - animated', (0.85, -0.12, 1.42), (0.13, 0.12, 0.12), skin)
cylinder_between('Girl other arm', (1.92, 0.02, 1.60), (2.15, -0.08, 1.30), 0.11, blue)

# ---------- Ball ----------
ball = uv('Colorful beach ball', (0.0, -0.55, 0.55), (0.48, 0.48, 0.48), yellow, 32, 24)
# Decorative colored patches on the front-facing side
uv('Ball orange panel', (-0.17, -0.96, 0.57), (0.20, 0.045, 0.25), orange)
uv('Ball teal panel', (0.18, -0.94, 0.57), (0.16, 0.045, 0.23), teal)

# ---------- Friendly dog ----------
dog_body = uv('Dalmatian body', (2.65, 0.45, 0.62), (0.55, 0.30, 0.35), white)
dog_head = uv('Dalmatian head', (2.38, 0.12, 1.02), (0.31, 0.29, 0.32), white)
uv('Dog nose', (2.38, -0.17, 0.98), (0.08, 0.06, 0.07), black)
uv('Dog spot', (2.68, 0.15, 0.91), (0.10, 0.06, 0.12), black)
for x in (2.32, 2.72):
    cylinder_between('Dog leg', (x, 0.38, 0.48), (x, 0.30, 0.10), 0.08, white)
dog_ear = uv('Dog ear', (2.18, 0.08, 1.22), (0.10, 0.12, 0.22), black)

# ---------- Teaching labels ----------
text_obj('BALL', 'Target word BALL', (-0.52, -1.25, 3.15), 0.72, yellow)
text_obj('Look! A ball!', 'Teaching prompt', (-2.45, -1.25, 3.72), 0.30, white)

# ---------- Animation ----------
def key_loc(obj, frame, loc):
    obj.location = loc
    obj.keyframe_insert(data_path='location', frame=frame)

# Ball gentle bounce while boy points
base = (0.0, -0.55, 0.55)
for f, z in [(1,0.55),(55,0.55),(70,0.92),(82,0.55),(94,0.82),(106,0.55),(118,0.72),(130,0.55),(600,0.55)]:
    key_loc(ball, f, (base[0], base[1], z))

# The hand/arm assembly gets a small teaching gesture; move hand and rotate arm together.
for f, loc in [(1,(-0.63,-0.10,1.43)),(40,(-0.63,-0.10,1.43)),(55,(-0.42,-0.10,1.58)),(95,(-0.42,-0.10,1.58)),(120,(-0.63,-0.10,1.43)),(600,(-0.63,-0.10,1.43))]:
    key_loc(boy_hand, f, loc)
# Girl copies the pointing gesture later in the lesson.
for f, loc in [(1,(0.85,-0.12,1.42)),(300,(0.85,-0.12,1.42)),(340,(0.60,-0.12,1.55)),(440,(0.60,-0.12,1.55)),(470,(0.85,-0.12,1.42)),(600,(0.85,-0.12,1.42))]:
    key_loc(girl_hand, f, loc)

# Floating word cue appears in stages (visibility keyframes)
word = text_obj('Ball!', 'Spoken word cue', (-0.35, -1.35, 2.55), 0.46, yellow)
for f, visible in [(1,False),(55,False),(56,True),(125,True),(126,False),(150,False),(151,True),(220,True),(221,False),(250,False),(251,True),(320,True),(321,False),(600,False)]:
    word.hide_render = not visible
    word.hide_viewport = not visible
    word.keyframe_insert(data_path='hide_render', frame=f)
    word.keyframe_insert(data_path='hide_viewport', frame=f)

# Timeline markers: 24 fps; total 25 seconds
for frame, label in [(1,'Scene / Look!'),(55,'Boy points: Ball'),(150,'Repeat after me'),(250,'Ball x3'),(340,'Girl repeats'),(500,'Very good!')]:
    scene.timeline_markers.new(label, frame=frame)

# ---------- Camera and lighting ----------
bpy.ops.object.camera_add(location=(0.0, -11.5, 4.2))
camera = bpy.context.object
camera.name = 'Teaching camera'
target = Vector((0.15, 0.0, 1.55))
camera.rotation_euler = (target - camera.location).to_track_quat('-Z', 'Y').to_euler()
camera.data.type = 'ORTHO'
camera.data.ortho_scale = 8.2
scene.camera = camera

bpy.ops.object.light_add(type='AREA', location=(-3.5, -4.5, 7.0))
key = bpy.context.object
key.name = 'Soft key light'
key.data.energy = 850
key.data.shape = 'DISK'
key.data.size = 5.0
key.rotation_euler = (Vector((0,0,1.0)) - key.location).to_track_quat('-Z','Y').to_euler()

bpy.ops.object.light_add(type='AREA', location=(4.0, 1.5, 5.0))
fill = bpy.context.object
fill.name = 'Soft fill light'
fill.data.energy = 500
fill.data.size = 4.0
fill.rotation_euler = (Vector((0,0,1.2)) - fill.location).to_track_quat('-Z','Y').to_euler()

# Set a clean opening frame and select camera
scene.frame_set(1)
bpy.context.view_layer.objects.active = camera
camera.select_set(True)

# Use Eevee for quick preview; Blender 4.x uses BLENDER_EEVEE_NEXT.
try:
    scene.render.engine = 'BLENDER_EEVEE_NEXT'
except:
    scene.render.engine = 'BLENDER_EEVEE'

print('BALL lesson prototype created. Preview frames 1–600, then render animation.')
print('Audio is not embedded yet. Add approved narration in the Video Sequencer before final MP4 export.')
