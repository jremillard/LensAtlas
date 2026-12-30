"""Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d11, d25
    1: (0.6, 0.8, 13.449, 0.279987),
    2: (7.282, 1.466, 6.102, 0.279524),
    3: (12.749, 0.8, 1.3, 0.279987),
}


def rows(d4, d9, d11, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (20.5698, 1.5, 1.84666),  # 1
        (15.2436, 0.38, None),
        (16.2889, 5.5, 1.6968),
        (1264.213, d4, None),
        (52.6236, 0.9, 1.834),  # 5
        (8.9934, 2.3, None),
        (-17.5175, 0.9, 1.6968),
        (13.0, 1.6, 1.69895),
        (25.3099, d9, None),
        (22.5861, 1.9, 1.84666),  # 10
        (-89.7285, d11, None),
        (INF, 1.5, None),
        (10.0989, 5.8658, 1.72342),
        (-38.4266, 0.5, None),
        (-12.5379, 1.0, 1.84666),  # 15
        (12.3959, 1.8688, None),
        (53.9661, 3.2, 1.6968),
        (-12.8206, 0.15, None),
        (25.9278, 2.3, 1.6968),
        (-41.7135, 4.0, None),  # 20
        (INF, 10.1, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
