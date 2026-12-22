import zipfile, os, textwrap, pathlib

ROOT = pathlib.Path("/sdcard/Download/TurtleDash")
FILES = {
    "project.godot": """[application]
config/name="Turtle Dash"
run/main_scene="res://scenes/main.tscn"

[display]
window/size/viewport_width=640
window/size/viewport_height=1136
window/stretch_mode=2
window/stretch_aspect=1
""",
    "export_presets.cfg": """[preset.0]
name="Android"
platform="Android"
android/package="com.yourname.turtledash"
android/min_sdk=24
android/target_sdk=34
android/archs=["arm64-v8a", "armeabi-v7a"]
""",
    "icon.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#1a8cff"/><ellipse cx="256" cy="340" rx="120" ry="80" fill="#2ecc71"/></svg>""",
    "autoload/globals.gd": """extends Node
var score=0; var high_score=0; var game_speed=1.0
func reset(): score=0; game_speed=1.0
func add(p): score+=p; if score>high_score: high_score=score""",
    "scripts/player.gd": open("scripts/player.gd").read() if os.path.exists("scripts/player.gd") else "extends CharacterBody2D\nclass_name Player\n# (paste the full player.gd from my previous reply here)",
    "scripts/bird.gd": "extends CharacterBody2D\nclass_name Bird\n# (paste bird.gd)",
    "scripts/crab.gd": "extends CharacterBody2D\nclass_name Crab\n# (paste crab.gd)",
    "scripts/main.gd": "extends Node2D\n# (paste main.gd)",
    "scenes/player.tscn": """[gd_scene load_steps=2 format=3]
[ext_resource path="res://scripts/player.gd" type="Script" id=1]
[node name="Player" type="CharacterBody2D"]
script = ExtResource(1)
[node name="Sprite2D" type="Sprite2D" parent="."]
[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = RectangleShape2D { x: 40, y: 30 }
[node name="AnimationPlayer" type="AnimationPlayer" parent="."]""",
    "scenes/bird.tscn": """[gd_scene load_steps=2 format=3]
[ext_resource path="res://scripts/bird.gd" type="Script" id=1]
[node name="Bird" type="CharacterBody2D"]
script = ExtResource(1)
[node name="Sprite2D" type="Sprite2D" parent="."]
[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = RectangleShape2D { x: 40, y: 20 }""",
    "scenes/crab.tscn": """[gd_scene load_steps=2 format=3]
[ext_resource path="res://scripts/crab.gd" type="Script" id=1]
[node name="Crab" type="CharacterBody2D"]
script = ExtResource(1)
[node name="Sprite2D" type="Sprite2D" parent="."]
[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = RectangleShape2D { x: 56, y: 36 }""",
    "scenes/main.tscn": """[gd_scene load_steps=5 format=3]
[ext_resource path="res://scripts/main.gd" type="Script" id=1]
[ext_resource path="res://scenes/player.tscn" type="PackedScene" id=2]
[ext_resource path="res://scenes/bird.tscn" type="PackedScene" id=3]
[ext_resource path="res://scenes/crab.tscn" type="PackedScene" id=4]
[node name="Main" type="Node2D"]
script = ExtResource(1)
[node name="Player" type="Node2D" parent="." instance=ExtResource(2)]
[node name="SpawnTimer" type="Timer" parent="."] wait_time=1.2 autostart=false
[node name="DifficultyTimer" type="Timer" parent="."] wait_time=8.0 autostart=false
[node name="WaterTrigger" type="Area2D" parent="."]
[node name="CollisionShape2D" type="CollisionShape2D" parent="WaterTrigger"] shape = RectangleShape2D { x: 400, y: 50 }
[node name="ParallaxBG" type="ParallaxBackground" parent="."]
[node name="Layer" type="ParallaxLayer" parent="ParallaxBG"] motion_scale = Vector2(0, 0.1)
[node name="ColorRect" type="ColorRect" parent="ParallaxBG/Layer"] color = Color(0.91, 0.83, 0.73)
""",
}

def write_zip():
    with zipfile.ZipFile(ROOT.with_suffix(".zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for rel, content in FILES.items():
            z.writestr(rel, textwrap.dedent(content).strip() + "\n")
    print(f"✅ Done → {ROOT.with_suffix('.zip')}")

if __name__ == "__main__":
    write_zip()
