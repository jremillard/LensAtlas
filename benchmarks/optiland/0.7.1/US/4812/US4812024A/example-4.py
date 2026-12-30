"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1337, 2.2632, 0.2013, 0.754213),
    2: (2.1554, 0.3071, 0.1358, 0.754293),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (7.7546, 0.1343, 1.80518),  # 1
        (3.4413, 0.5908, 1.51633),
        (-9.5301, 0.0161, None),
        (2.7632, 0.3867, 1.60311),
        (11.2168, d5, None),  # 5
        (14.3049, 0.0859, 1.713),
        (1.2157, 0.3111, None),
        (-1.6307, 0.0859, 1.713),
        (1.6315, 0.2578, 1.84666),
        (-82.054, d10, None),  # 10
        (-2.373, 0.0967, 1.713),
        (-14.7996, d12, None),
        (12.7764, 0.419, 1.6968),
        (-2.0921, 0.1074, None),
        (INF, 0.2149, None),  # 15
        (3.7329, 0.333, 1.65844),
        (-7.6025, 0.1448, None),
        (-2.3838, 0.1074, 1.80518),
        (-13.7788, 0.0161, None),
        (3.2163, 0.2363, 1.65844),  # 20
        (26.3335, 1.7188, None),
        (9.5453, 0.0859, 1.80518),
        (1.9093, 0.0654, None),
        (3.0351, 0.333, 1.56384),
        (-3.035, 0.0161, None),  # 25
        (2.1092, 0.3008, 1.51742),
        (-11.8616, 0.4297, None),
        (INF, 0.5908, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812024A/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
