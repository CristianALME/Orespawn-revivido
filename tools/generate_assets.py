#!/usr/bin/env python3
"""
Generador de assets propios para OreSpawn Reborn Java - Fase 1.

Crea desde cero, de forma determinista:
  - Texturas pixel-art 16x16 de bloques e items (dibujadas por codigo).
  - Texturas de capas de armadura 64x32.
  - Modelos, blockstates, idiomas (es_es / en_us).
  - Recetas, loot tables, tags de mineria.
  - Generacion de menas (configured/placed features + biome modifier).

Ningun asset procede del mod original: todo se dibuja aqui con paletas
y formas propias.
"""
import json
import random
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "src" / "main" / "resources"
MODID = "orespawn_reborn_java"
ASSETS = RES / "assets" / MODID
DATA = RES / "data"

# ----------------------------------------------------------------------
# Paletas propias por material: (contorno, oscuro, principal, claro, palido, acento)
# ----------------------------------------------------------------------
PALETTES = {
    "amethyst": ("#2a0f45", "#4b1d7a", "#8b3fd9", "#c07dff", "#e6ccff", "#f2c230"),
    "ruby":     ("#450510", "#7a0d1d", "#d91f3c", "#ff5c73", "#ffc2cc", "#f2c230"),
    "emerald":  ("#023d21", "#046a3a", "#0fbf6e", "#4fe39a", "#b8ffd9", "#f2c230"),
    "titanium": ("#333a42", "#5a6470", "#9aa7b4", "#d3dde6", "#f2f6fa", "#7fd4ff"),
    "uranium":  ("#3d4500", "#6a7a00", "#b8d40f", "#e6f74f", "#fbffc2", "#57ff8a"),
    "salt":     ("#8a979f", "#b9c4cc", "#eef4f7", "#ffffff", "#ffffff", "#cfe8f2"),
    "ultimate": ("#053638", "#0b5e63", "#12b5a5", "#4fe3d0", "#c2fff4", "#f2c230"),
}
WOOD = ("#3a2410", "#6b4423", "#96683a", "#c49a63")


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def pal(name):
    return [hex_rgb(c) for c in PALETTES[name]]


def new_img(w=16, h=16):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def save(img, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)


def speckle(draw, rng, colors, count, box=(0, 0, 15, 15)):
    for _ in range(count):
        x = rng.randint(box[0], box[2])
        y = rng.randint(box[1], box[3])
        draw.point((x, y), fill=rng.choice(colors))


# ----------------------------------------------------------------------
# Texturas de bloque
# ----------------------------------------------------------------------
def stone_base(deepslate, rng):
    img = new_img()
    d = ImageDraw.Draw(img)
    if deepslate:
        base, dark, light = hex_rgb("#4a4a52"), hex_rgb("#35353d"), hex_rgb("#5d5d68")
    else:
        base, dark, light = hex_rgb("#7d7d7d"), hex_rgb("#666666"), hex_rgb("#969696")
    d.rectangle([0, 0, 15, 15], fill=base)
    speckle(d, rng, [dark, light], 70)
    for y in (3, 7, 11):
        for x in range(16):
            if rng.random() < 0.7:
                d.point((x, y + rng.randint(0, 1)), fill=dark)
    return img


def ore_texture(material, deepslate):
    rng = random.Random(f"ore-{material}-{deepslate}")
    img = stone_base(deepslate, rng)
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    clusters = [(3, 3), (11, 2), (7, 7), (2, 11), (12, 12), (8, 13)]
    for cx, cy in clusters:
        # cristal / pepita incrustada: rombo con faceta clara
        d.polygon([(cx, cy - 2), (cx + 2, cy), (cx, cy + 2), (cx - 2, cy)], fill=outline)
        d.polygon([(cx, cy - 1), (cx + 1, cy), (cx, cy + 1), (cx - 1, cy)], fill=main)
        d.point((cx, cy - 1), fill=pale)
        d.point((cx - 1, cy), fill=light)
        d.point((cx + 1, cy + 1), fill=dark)
    if material == "uranium":
        speckle(d, rng, [accent], 6)
    return img


def storage_texture(material):
    rng = random.Random(f"block-{material}")
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    d.rectangle([0, 0, 15, 15], fill=dark)
    d.rectangle([1, 1, 14, 14], fill=main)
    d.rectangle([1, 1, 14, 2], fill=light)
    d.rectangle([1, 13, 14, 14], fill=dark)
    d.rectangle([3, 3, 12, 12], outline=outline)
    d.rectangle([4, 4, 11, 11], fill=main)
    # emblema central: gema rombo
    d.polygon([(8, 4), (11, 8), (8, 12), (5, 8)], fill=outline)
    d.polygon([(8, 5), (10, 8), (8, 11), (6, 8)], fill=light)
    d.polygon([(8, 5), (10, 8), (8, 8)], fill=pale)
    d.point((8, 8), fill=accent)
    for x, y in [(1, 1), (14, 1), (1, 14), (14, 14)]:
        d.point((x, y), fill=pale)
    speckle(d, rng, [light, dark], 14, box=(2, 2, 13, 13))
    return img


# ----------------------------------------------------------------------
# Texturas de item
# ----------------------------------------------------------------------
def gem_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    d.polygon([(5, 2), (11, 2), (14, 6), (8, 14), (2, 6)], fill=outline)
    d.polygon([(5, 3), (11, 3), (13, 6), (8, 13), (3, 6)], fill=main)
    d.polygon([(5, 3), (8, 3), (8, 6), (3, 6)], fill=light)
    d.polygon([(8, 3), (11, 3), (13, 6), (8, 6)], fill=pale)
    d.polygon([(3, 6), (8, 6), (8, 13)], fill=dark)
    d.line([(3, 6), (13, 6)], fill=outline)
    d.point((6, 4), fill=(255, 255, 255, 255))
    return img


def nugget_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    for cx, cy, r in [(6, 6, 3), (11, 9, 2), (5, 11, 2)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=outline)
        d.ellipse([cx - r + 1, cy - r + 1, cx + r - 1, cy + r - 1], fill=main)
        d.point((cx - 1, cy - 1), fill=pale)
        d.point((cx + 1, cy + 1), fill=dark)
    return img


def ingot_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    d.polygon([(4, 5), (12, 5), (14, 11), (2, 11)], fill=outline)
    d.polygon([(5, 6), (11, 6), (12, 10), (4, 10)], fill=main)
    d.polygon([(5, 6), (11, 6), (12, 8), (4, 8)], fill=light)
    d.line([(4, 10), (12, 10)], fill=dark)
    d.line([(6, 6), (10, 6)], fill=pale)
    if material == "ultimate":
        d.line([(5, 9), (11, 9)], fill=accent)
    return img


def salt_texture():
    rng = random.Random("salt-item")
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal("salt")
    d.polygon([(2, 13), (5, 7), (8, 5), (11, 7), (14, 13)], fill=outline)
    d.polygon([(3, 12), (6, 8), (8, 6), (10, 8), (13, 12)], fill=main)
    d.polygon([(6, 8), (8, 6), (9, 9), (7, 11)], fill=light)
    speckle(d, rng, [dark, accent], 12, box=(4, 7, 12, 12))
    d.point((8, 6), fill=(255, 255, 255, 255))
    return img


def handle(d, x0=3, y0=13, x1=8, y1=8):
    wo, wd, wm, wl = [hex_rgb(c) for c in WOOD]
    d.line([(x0, y0), (x1, y1)], fill=wo, width=3)
    d.line([(x0, y0), (x1, y1)], fill=wm, width=1)
    d.point((x0, y0), fill=wd)


def sword_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    # hoja diagonal
    d.polygon([(7, 9), (13, 1), (15, 1), (15, 3), (9, 10)], fill=outline)
    d.polygon([(8, 9), (13, 2), (14, 2), (9, 9)], fill=main)
    d.line([(9, 8), (13, 3)], fill=pale)
    d.line([(8, 9), (12, 4)], fill=light)
    # guarda dorada
    d.line([(5, 9), (9, 13)], fill=outline, width=3)
    d.line([(5, 9), (9, 13)], fill=accent, width=1)
    handle(d, 2, 14, 6, 11)
    d.ellipse([0, 13, 3, 15], fill=outline)
    d.point((1, 14), fill=accent)
    return img


def pickaxe_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    handle(d, 3, 14, 9, 6)
    # cabeza curvada
    pts = [(1, 6), (3, 3), (7, 1), (11, 1), (14, 3), (15, 6)]
    d.line(pts, fill=outline, width=4)
    d.line(pts, fill=main, width=2)
    d.line([(3, 3), (7, 1), (11, 1)], fill=pale, width=1)
    d.point((1, 7), fill=dark)
    d.point((15, 7), fill=dark)
    return img


def axe_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    handle(d, 3, 14, 9, 5)
    d.polygon([(8, 2), (14, 1), (15, 5), (13, 9), (9, 8)], fill=outline)
    d.polygon([(9, 3), (13, 2), (14, 5), (12, 8), (9, 7)], fill=main)
    d.polygon([(12, 2), (14, 5), (12, 8)], fill=light)
    d.line([(13, 2), (14, 5), (12, 8)], fill=pale)
    return img


def shovel_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    handle(d, 3, 14, 9, 8)
    d.polygon([(9, 7), (12, 1), (15, 1), (15, 4), (11, 9)], fill=outline)
    d.polygon([(10, 7), (12, 2), (14, 2), (14, 4), (11, 8)], fill=main)
    d.line([(12, 3), (11, 7)], fill=pale)
    return img


def hoe_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    handle(d, 3, 14, 10, 5)
    d.polygon([(8, 3), (14, 2), (15, 4), (10, 6), (8, 5)], fill=outline)
    d.polygon([(9, 3), (13, 3), (14, 4), (10, 5)], fill=main)
    d.line([(9, 3), (13, 3)], fill=pale)
    return img


def helmet_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    d.pieslice([2, 1, 13, 13], 180, 360, fill=outline)
    d.rectangle([2, 7, 13, 11], fill=outline)
    d.pieslice([3, 2, 12, 12], 180, 360, fill=main)
    d.rectangle([3, 7, 12, 10], fill=main)
    d.arc([4, 3, 11, 11], 180, 300, fill=pale, width=1)
    d.rectangle([4, 8, 11, 9], fill=dark)  # visera
    d.line([(3, 11), (12, 11)], fill=accent if material == "ultimate" else dark)
    d.point((8, 3), fill=pale)
    return img


def chestplate_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    d.polygon([(4, 2), (6, 4), (10, 4), (12, 2), (14, 5), (12, 7), (12, 14), (4, 14), (4, 7), (2, 5)], fill=outline)
    d.polygon([(5, 3), (6, 5), (10, 5), (11, 3), (13, 5), (11, 7), (11, 13), (5, 13), (5, 7), (3, 5)], fill=main)
    d.line([(8, 5), (8, 13)], fill=dark)
    d.polygon([(8, 7), (10, 9), (8, 11), (6, 9)], fill=light)
    d.point((8, 9), fill=accent)
    d.line([(5, 13), (11, 13)], fill=dark)
    return img


def leggings_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    d.rectangle([3, 2, 12, 5], fill=outline)
    d.rectangle([3, 5, 7, 14], fill=outline)
    d.rectangle([9, 5, 12, 14], fill=outline)
    d.rectangle([4, 3, 11, 4], fill=main)
    d.rectangle([4, 5, 6, 13], fill=main)
    d.rectangle([10, 5, 11, 13], fill=main)
    d.line([(4, 3), (11, 3)], fill=pale)
    d.line([(4, 13), (6, 13)], fill=dark)
    d.line([(10, 13), (11, 13)], fill=dark)
    if material == "ultimate":
        d.line([(4, 4), (11, 4)], fill=accent)
    return img


def boots_texture(material):
    img = new_img()
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    for x in (2, 9):
        d.polygon([(x, 4), (x + 4, 4), (x + 4, 10), (x + 5, 12), (x + 5, 14), (x, 14)], fill=outline)
        d.polygon([(x + 1, 5), (x + 3, 5), (x + 3, 10), (x + 4, 12), (x + 4, 13), (x + 1, 13)], fill=main)
        d.line([(x + 1, 5), (x + 3, 5)], fill=pale)
        d.line([(x + 1, 13), (x + 4, 13)], fill=dark)
    return img


def armor_layer_texture(material, layer):
    rng = random.Random(f"armor-{material}-{layer}")
    img = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    outline, dark, main, light, pale, accent = pal(material)
    base = main if layer == 1 else dark
    d.rectangle([0, 0, 63, 31], fill=base)
    for y in range(0, 32, 4):
        d.line([(0, y), (63, y)], fill=dark if layer == 1 else outline)
    for y in range(2, 32, 8):
        d.line([(0, y), (63, y)], fill=light)
    if material == "ultimate":
        for y in (6, 14, 22, 30):
            d.line([(0, y), (63, y)], fill=accent)
    speckle(d, rng, [light, pale, dark], 160)
    return img


# ----------------------------------------------------------------------
# Datos del contenido
# ----------------------------------------------------------------------
ORES = ["amethyst", "ruby", "titanium", "uranium", "salt"]
STORAGE = ["amethyst", "ruby", "titanium", "uranium", "salt", "ultimate"]
GEAR = ["amethyst", "emerald", "ruby", "ultimate"]
GEAR_MATERIAL_ITEM = {
    "amethyst": f"{MODID}:amethyst",
    "emerald": "minecraft:emerald",
    "ruby": f"{MODID}:ruby",
    "ultimate": f"{MODID}:ultimate_ingot",
}
TOOLS = ["sword", "pickaxe", "axe", "shovel", "hoe"]
ARMOR = ["helmet", "chestplate", "leggings", "boots"]

BLOCKS = [f"{m}_ore" for m in ORES] + [f"deepslate_{m}_ore" for m in ORES] + \
         [f"{m}_block" for m in STORAGE]
MATERIAL_ITEMS = ["amethyst", "ruby", "titanium_nugget", "titanium_ingot",
                  "uranium_nugget", "uranium_ingot", "salt", "ultimate_ingot"]
GEAR_ITEMS = [f"{g}_{t}" for g in GEAR for t in TOOLS] + \
             [f"{g}_{a}" for g in GEAR for a in ARMOR]

NAMES_EN = {
    "amethyst_ore": "Amethyst Ore", "deepslate_amethyst_ore": "Deepslate Amethyst Ore",
    "ruby_ore": "Ruby Ore", "deepslate_ruby_ore": "Deepslate Ruby Ore",
    "titanium_ore": "Titanium Ore", "deepslate_titanium_ore": "Deepslate Titanium Ore",
    "uranium_ore": "Uranium Ore", "deepslate_uranium_ore": "Deepslate Uranium Ore",
    "salt_ore": "Salt Ore", "deepslate_salt_ore": "Deepslate Salt Ore",
    "amethyst_block": "Block of Amethyst", "ruby_block": "Block of Ruby",
    "titanium_block": "Block of Titanium", "uranium_block": "Block of Uranium",
    "salt_block": "Block of Salt", "ultimate_block": "Block of Ultimate",
    "amethyst": "Amethyst", "ruby": "Ruby",
    "titanium_nugget": "Titanium Nugget", "titanium_ingot": "Titanium Ingot",
    "uranium_nugget": "Uranium Nugget", "uranium_ingot": "Uranium Ingot",
    "salt": "Salt", "ultimate_ingot": "Ultimate Ingot",
}
NAMES_ES = {
    "amethyst_ore": "Mena de amatista", "deepslate_amethyst_ore": "Mena de amatista de pizarra profunda",
    "ruby_ore": "Mena de rubí", "deepslate_ruby_ore": "Mena de rubí de pizarra profunda",
    "titanium_ore": "Mena de titanio", "deepslate_titanium_ore": "Mena de titanio de pizarra profunda",
    "uranium_ore": "Mena de uranio", "deepslate_uranium_ore": "Mena de uranio de pizarra profunda",
    "salt_ore": "Mena de sal", "deepslate_salt_ore": "Mena de sal de pizarra profunda",
    "amethyst_block": "Bloque de amatista", "ruby_block": "Bloque de rubí",
    "titanium_block": "Bloque de titanio", "uranium_block": "Bloque de uranio",
    "salt_block": "Bloque de sal", "ultimate_block": "Bloque ultimate",
    "amethyst": "Amatista", "ruby": "Rubí",
    "titanium_nugget": "Pepita de titanio", "titanium_ingot": "Lingote de titanio",
    "uranium_nugget": "Pepita de uranio", "uranium_ingot": "Lingote de uranio",
    "salt": "Sal", "ultimate_ingot": "Lingote ultimate",
}
GEAR_EN = {"amethyst": "Amethyst", "emerald": "Emerald", "ruby": "Ruby", "ultimate": "Ultimate"}
GEAR_ES = {"amethyst": "amatista", "emerald": "esmeralda", "ruby": "rubí", "ultimate": "ultimate"}
TOOL_EN = {"sword": "Sword", "pickaxe": "Pickaxe", "axe": "Axe", "shovel": "Shovel", "hoe": "Hoe"}
TOOL_ES = {"sword": "Espada", "pickaxe": "Pico", "axe": "Hacha", "shovel": "Pala", "hoe": "Azada"}
ARMOR_EN = {"helmet": "Helmet", "chestplate": "Chestplate", "leggings": "Leggings", "boots": "Boots"}
ARMOR_ES = {"helmet": "Casco", "chestplate": "Pechera", "leggings": "Pantalones", "boots": "Botas"}

for g in GEAR:
    for t in TOOLS:
        NAMES_EN[f"{g}_{t}"] = f"{GEAR_EN[g]} {TOOL_EN[t]}"
        NAMES_ES[f"{g}_{t}"] = f"{TOOL_ES[t]} de {GEAR_ES[g]}"
    for a in ARMOR:
        NAMES_EN[f"{g}_{a}"] = f"{GEAR_EN[g]} {ARMOR_EN[a]}"
        NAMES_ES[f"{g}_{a}"] = f"{ARMOR_ES[a]} de {GEAR_ES[g]}"


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def generate_textures():
    tex_block = ASSETS / "textures" / "block"
    tex_item = ASSETS / "textures" / "item"
    tex_armor = ASSETS / "textures" / "models" / "armor"
    for m in ORES:
        save(ore_texture(m, False), tex_block / f"{m}_ore.png")
        save(ore_texture(m, True), tex_block / f"deepslate_{m}_ore.png")
    for m in STORAGE:
        save(storage_texture(m), tex_block / f"{m}_block.png")

    save(gem_texture("amethyst"), tex_item / "amethyst.png")
    save(gem_texture("ruby"), tex_item / "ruby.png")
    save(nugget_texture("titanium"), tex_item / "titanium_nugget.png")
    save(ingot_texture("titanium"), tex_item / "titanium_ingot.png")
    save(nugget_texture("uranium"), tex_item / "uranium_nugget.png")
    save(ingot_texture("uranium"), tex_item / "uranium_ingot.png")
    save(salt_texture(), tex_item / "salt.png")
    save(ingot_texture("ultimate"), tex_item / "ultimate_ingot.png")

    tool_fn = {"sword": sword_texture, "pickaxe": pickaxe_texture, "axe": axe_texture,
               "shovel": shovel_texture, "hoe": hoe_texture}
    armor_fn = {"helmet": helmet_texture, "chestplate": chestplate_texture,
                "leggings": leggings_texture, "boots": boots_texture}
    for g in GEAR:
        for t, fn in tool_fn.items():
            save(fn(g), tex_item / f"{g}_{t}.png")
        for a, fn in armor_fn.items():
            save(fn(g), tex_item / f"{g}_{a}.png")
        save(armor_layer_texture(g, 1), tex_armor / f"{g}_layer_1.png")
        save(armor_layer_texture(g, 2), tex_armor / f"{g}_layer_2.png")


def generate_models_and_lang():
    for b in BLOCKS:
        write_json(ASSETS / "blockstates" / f"{b}.json",
                   {"variants": {"": {"model": f"{MODID}:block/{b}"}}})
        write_json(ASSETS / "models" / "block" / f"{b}.json",
                   {"parent": "minecraft:block/cube_all",
                    "textures": {"all": f"{MODID}:block/{b}"}})
        write_json(ASSETS / "models" / "item" / f"{b}.json",
                   {"parent": f"{MODID}:block/{b}"})
    for i in MATERIAL_ITEMS:
        write_json(ASSETS / "models" / "item" / f"{i}.json",
                   {"parent": "minecraft:item/generated",
                    "textures": {"layer0": f"{MODID}:item/{i}"}})
    for g in GEAR:
        for t in TOOLS:
            write_json(ASSETS / "models" / "item" / f"{g}_{t}.json",
                       {"parent": "minecraft:item/handheld",
                        "textures": {"layer0": f"{MODID}:item/{g}_{t}"}})
        for a in ARMOR:
            write_json(ASSETS / "models" / "item" / f"{g}_{a}.json",
                       {"parent": "minecraft:item/generated",
                        "textures": {"layer0": f"{MODID}:item/{g}_{a}"}})

    en = {f"itemGroup.{MODID}.phase1": "OreSpawn Reborn Java - Phase 1"}
    es = {f"itemGroup.{MODID}.phase1": "OreSpawn Reborn Java - Fase 1"}
    for b in BLOCKS:
        en[f"block.{MODID}.{b}"] = NAMES_EN[b]
        es[f"block.{MODID}.{b}"] = NAMES_ES[b]
    for i in MATERIAL_ITEMS + GEAR_ITEMS:
        en[f"item.{MODID}.{i}"] = NAMES_EN[i]
        es[f"item.{MODID}.{i}"] = NAMES_ES[i]
    write_json(ASSETS / "lang" / "en_us.json", en)
    write_json(ASSETS / "lang" / "es_es.json", es)


def shaped(pattern, key, result, count=1, category="misc"):
    return {"type": "minecraft:crafting_shaped", "category": category,
            "pattern": pattern,
            "key": {k: {"item": v} for k, v in key.items()},
            "result": {"id": result, "count": count}}


def shapeless(ingredients, result, count=1, category="misc"):
    return {"type": "minecraft:crafting_shapeless", "category": category,
            "ingredients": [{"item": i} for i in ingredients],
            "result": {"id": result, "count": count}}


def cooking(kind, ingredient, result, count, xp, time):
    return {"type": f"minecraft:{kind}", "category": "misc",
            "ingredient": {"item": ingredient},
            "result": {"id": result, "count": count},
            "experience": xp, "cookingtime": time}


def generate_recipes():
    out = DATA / MODID / "recipe"
    storage_material = {
        "amethyst": f"{MODID}:amethyst", "ruby": f"{MODID}:ruby",
        "titanium": f"{MODID}:titanium_ingot", "uranium": f"{MODID}:uranium_ingot",
        "salt": f"{MODID}:salt", "ultimate": f"{MODID}:ultimate_ingot",
    }
    for m in STORAGE:
        write_json(out / f"{m}_block.json",
                   shaped(["###", "###", "###"], {"#": storage_material[m]},
                          f"{MODID}:{m}_block", category="building"))
        write_json(out / f"{m}_from_block.json",
                   shapeless([f"{MODID}:{m}_block"], storage_material[m], count=9))

    for m in ("titanium", "uranium"):
        write_json(out / f"{m}_ingot_from_nuggets.json",
                   shaped(["###", "###", "###"], {"#": f"{MODID}:{m}_nugget"},
                          f"{MODID}:{m}_ingot"))
        write_json(out / f"{m}_nugget_from_ingot.json",
                   shapeless([f"{MODID}:{m}_ingot"], f"{MODID}:{m}_nugget", count=9))

    # Aleacion ultimate (simplificacion propia de la fase 1):
    # 4 lingotes de titanio + 4 de uranio + 1 de hierro -> 4 lingotes ultimate.
    write_json(out / "ultimate_ingot.json",
               shaped(["TUT", "UIU", "TUT"],
                      {"T": f"{MODID}:titanium_ingot", "U": f"{MODID}:uranium_ingot",
                       "I": "minecraft:iron_ingot"},
                      f"{MODID}:ultimate_ingot", count=4))

    smelt = {
        "amethyst_ore": (f"{MODID}:amethyst", 1, 1.0),
        "deepslate_amethyst_ore": (f"{MODID}:amethyst", 1, 1.0),
        "ruby_ore": (f"{MODID}:ruby", 1, 1.2),
        "deepslate_ruby_ore": (f"{MODID}:ruby", 1, 1.2),
        "titanium_ore": (f"{MODID}:titanium_nugget", 4, 0.7),
        "deepslate_titanium_ore": (f"{MODID}:titanium_nugget", 4, 0.7),
        "uranium_ore": (f"{MODID}:uranium_nugget", 4, 0.7),
        "deepslate_uranium_ore": (f"{MODID}:uranium_nugget", 4, 0.7),
        "salt_ore": (f"{MODID}:salt", 2, 0.2),
        "deepslate_salt_ore": (f"{MODID}:salt", 2, 0.2),
    }
    for ore, (result, count, xp) in smelt.items():
        write_json(out / f"{ore}_smelting.json",
                   cooking("smelting", f"{MODID}:{ore}", result, count, xp, 200))
        write_json(out / f"{ore}_blasting.json",
                   cooking("blasting", f"{MODID}:{ore}", result, count, xp, 100))

    tool_patterns = {
        "sword": (["#", "#", "S"], {"#": None, "S": "minecraft:stick"}),
        "pickaxe": (["###", " S ", " S "], {"#": None, "S": "minecraft:stick"}),
        "axe": (["##", "#S", " S"], {"#": None, "S": "minecraft:stick"}),
        "shovel": (["#", "S", "S"], {"#": None, "S": "minecraft:stick"}),
        "hoe": (["##", " S", " S"], {"#": None, "S": "minecraft:stick"}),
    }
    armor_patterns = {
        "helmet": ["###", "# #"],
        "chestplate": ["# #", "###", "###"],
        "leggings": ["###", "# #", "# #"],
        "boots": ["# #", "# #"],
    }
    for g in GEAR:
        mat = GEAR_MATERIAL_ITEM[g]
        for t, (pattern, key) in tool_patterns.items():
            k = dict(key)
            k["#"] = mat
            write_json(out / f"{g}_{t}.json",
                       shaped(pattern, k, f"{MODID}:{g}_{t}", category="equipment"))
        for a, pattern in armor_patterns.items():
            write_json(out / f"{g}_{a}.json",
                       shaped(pattern, {"#": mat}, f"{MODID}:{g}_{a}", category="equipment"))


SILK_TOUCH = {
    "condition": "minecraft:match_tool",
    "predicate": {"predicates": {"minecraft:enchantments": [
        {"enchantments": "minecraft:silk_touch", "levels": {"min": 1}}]}},
}
EXPLOSION_DECAY = {"function": "minecraft:explosion_decay"}


def ore_loot(block, drop_item, functions):
    return {
        "type": "minecraft:block",
        "pools": [{
            "rolls": 1,
            "entries": [{
                "type": "minecraft:alternatives",
                "children": [
                    {"type": "minecraft:item", "name": f"{MODID}:{block}",
                     "conditions": [SILK_TOUCH]},
                    {"type": "minecraft:item", "name": drop_item,
                     "functions": functions + [EXPLOSION_DECAY]},
                ],
            }],
        }],
    }


def generate_loot_and_tags():
    out = DATA / MODID / "loot_table" / "blocks"
    fortune = [{"function": "minecraft:apply_bonus", "enchantment": "minecraft:fortune",
                "formula": "minecraft:ore_drops"}]
    drops = {
        "amethyst": (f"{MODID}:amethyst", fortune),
        "ruby": (f"{MODID}:ruby", fortune),
        "titanium": (f"{MODID}:titanium_nugget",
                     [{"function": "minecraft:set_count",
                       "count": {"type": "minecraft:uniform", "min": 2, "max": 4}}] + fortune),
        "uranium": (f"{MODID}:uranium_nugget",
                    [{"function": "minecraft:set_count",
                      "count": {"type": "minecraft:uniform", "min": 2, "max": 4}}] + fortune),
        "salt": (f"{MODID}:salt",
                 [{"function": "minecraft:set_count",
                   "count": {"type": "minecraft:uniform", "min": 2, "max": 4}},
                  {"function": "minecraft:apply_bonus", "enchantment": "minecraft:fortune",
                   "formula": "minecraft:uniform_bonus_count",
                   "parameters": {"bonusMultiplier": 1}}]),
    }
    for m in ORES:
        item, functions = drops[m]
        write_json(out / f"{m}_ore.json", ore_loot(f"{m}_ore", item, functions))
        write_json(out / f"deepslate_{m}_ore.json",
                   ore_loot(f"deepslate_{m}_ore", item, functions))
    for m in STORAGE:
        write_json(out / f"{m}_block.json", {
            "type": "minecraft:block",
            "pools": [{"rolls": 1, "entries": [
                {"type": "minecraft:item", "name": f"{MODID}:{m}_block"}],
                "conditions": [{"condition": "minecraft:survives_explosion"}]}],
        })

    tags = DATA / "minecraft" / "tags" / "block"
    write_json(tags / "mineable" / "pickaxe.json",
               {"replace": False, "values": [f"{MODID}:{b}" for b in BLOCKS]})
    iron = ["amethyst_ore", "deepslate_amethyst_ore", "salt_ore", "deepslate_salt_ore",
            "amethyst_block", "salt_block"]
    diamond = ["ruby_ore", "deepslate_ruby_ore", "titanium_ore", "deepslate_titanium_ore",
               "uranium_ore", "deepslate_uranium_ore",
               "ruby_block", "titanium_block", "uranium_block", "ultimate_block"]
    write_json(tags / "needs_iron_tool.json",
               {"replace": False, "values": [f"{MODID}:{b}" for b in iron]})
    write_json(tags / "needs_diamond_tool.json",
               {"replace": False, "values": [f"{MODID}:{b}" for b in diamond]})


# Generacion: (tamano veta, intentos por chunk, y_min, y_max, descarte al aire)
WORLDGEN = {
    "salt":     (9, 14, -32, 80, 0.0),
    "amethyst": (6, 4, -64, -16, 0.5),
    "titanium": (7, 7, -64, 16, 0.25),
    "uranium":  (6, 6, -64, 0, 0.25),
    "ruby":     (5, 4, -64, -24, 0.5),
}


def generate_worldgen():
    configured = DATA / MODID / "worldgen" / "configured_feature"
    placed = DATA / MODID / "worldgen" / "placed_feature"
    for m, (size, count, y_min, y_max, discard) in WORLDGEN.items():
        write_json(configured / f"{m}_ore.json", {
            "type": "minecraft:ore",
            "config": {
                "size": size,
                "discard_chance_on_air_exposure": discard,
                "targets": [
                    {"target": {"predicate_type": "minecraft:tag_match",
                                "tag": "minecraft:stone_ore_replaceables"},
                     "state": {"Name": f"{MODID}:{m}_ore"}},
                    {"target": {"predicate_type": "minecraft:tag_match",
                                "tag": "minecraft:deepslate_ore_replaceables"},
                     "state": {"Name": f"{MODID}:deepslate_{m}_ore"}},
                ],
            },
        })
        write_json(placed / f"{m}_ore.json", {
            "feature": f"{MODID}:{m}_ore",
            "placement": [
                {"type": "minecraft:count", "count": count},
                {"type": "minecraft:in_square"},
                {"type": "minecraft:height_range",
                 "height": {"type": "minecraft:trapezoid",
                            "min_inclusive": {"absolute": y_min},
                            "max_inclusive": {"absolute": y_max}}},
                {"type": "minecraft:biome"},
            ],
        })
    write_json(DATA / MODID / "neoforge" / "biome_modifier" / "add_phase1_ores.json", {
        "type": "neoforge:add_features",
        "biomes": "#minecraft:is_overworld",
        "features": [f"{MODID}:{m}_ore" for m in WORLDGEN],
        "step": "underground_ores",
    })


def main():
    generate_textures()
    generate_models_and_lang()
    generate_recipes()
    generate_loot_and_tags()
    generate_worldgen()
    print("Assets generados en", RES)


if __name__ == "__main__":
    main()
