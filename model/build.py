"""Run with Blender 4.5 LTS in background mode; see README.md."""
from pathlib import Path
import sys, json
import bpy
from mathutils import Vector

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'model'))
import geom, architecture, siteplan, sports

out=ROOT/'output'
out.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
scene.name='宁波中学 · 学府路 61 号'
scene['attribution']='Map data © OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright'
scene['scope']='Non-official exterior study. Heights, landscape and details are approximate.'
siteplan.build()
architecture.build()
sports.build()
occluders=siteplan.ao
for (name,kind),(pts,faces,colors) in geom.meshes.items():
    if '香樟' in name: continue
    for f in faces:
        z=pts[f[0]][2]
        if z<.33 or not all(abs(pts[i][2]-z)<.01 for i in f): continue
        poly=[(pts[i][0],pts[i][1]) for i in f]
        if sum(a*d-b*c for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]))>1:
            occluders.append((z,poly))
(out/'height.json').write_text(json.dumps(occluders),encoding='utf8')
lamps=[]
for (name,kind),(pts,faces,colors) in geom.meshes.items():
    if kind=='Lamp':
        lamps.extend([[round(sum(p[j] for p in pts[i:i+8])/8,2) for j in range(3)] for i in range(0,len(pts),8)])
(ROOT/'public'/'lamps.json').write_text(json.dumps(lamps),encoding='utf8')
geom.realize()
center=Vector((-97,44,2))
bpy.ops.object.camera_add(location=(133,665,573))
cam=bpy.context.object
cam.name='全景 · 北门'
cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.lens=49
cam.data.clip_end=3000
scene.camera=cam
bpy.ops.object.light_add(type='SUN',location=(150,190,310))
sun=bpy.context.object
sun.name='日照'
sun.rotation_euler=(center-sun.location).to_track_quat('-Z','Y').to_euler()
sun.data.energy=2.25
sun.data.angle=.075
scene.world=bpy.data.worlds.new('天光')
scene.world.color=(.56,.69,.81)
scene.render.resolution_x=1920
scene.render.resolution_y=1280
scene.view_settings.view_transform='Standard'
bpy.ops.object.select_all(action='DESELECT')
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.clip_end=3500
            space.clip_start=.26
            space.overlay.show_overlays=False
            space.shading.color_type='VERTEX'
            space.shading.light='STUDIO'
            space.shading.show_cavity=True
            space.shading.cavity_type='WORLD'
            space.region_3d.view_location=center
            space.region_3d.view_distance=536
            space.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
            space.region_3d.view_perspective='ORTHO'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Ningbo-High-School.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(out/'campus.glb'),export_format='GLB',
    export_texcoords=False,export_normals=True,export_vertex_color='MATERIAL',
    export_animations=False,export_cameras=False,export_lights=False,
    export_copyright=scene['attribution'])
print('Exported',len(bpy.data.objects),'objects.')
