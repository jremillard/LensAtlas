"""Zoom lens for a 35 mm camera, 11 elements, 35.9 to 102.8 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d21
    1: (0.75, 31.686, 3.487, 43.0771),
    2: (7.369, 21.145, 14.029, 43.0754),
    3: (25.915, 2.042, 33.131, 43.0729),
}


def rows(d3, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (66.425, 1.5, 1.80518),  # 1
        (40.65, 5.558, 1.816),
        (404.275, d3, None),
        (150.71, 1.2, 1.863),
        (18.306, 6.4, None),  # 5
        (-58.185, 1.4, 1.618),
        (140.647, 0.1, None),
        (33.26, 3.8, 1.76182),
        (661.231, d9, None),
        (32.902, 3.738, 1.757),  # 10
        (385.181, 4.361, None),
        (23.859, 3.738, 1.6968),
        (66.112, 1.869, None),
        (-144.03, 3.738, 1.84666),
        (21.022, 2.492, None),  # 15
        (106.023, 3.115, 1.62004),
        (-36.988, d17, None),
        (46.559, 3.0, 1.66892),
        (231.635, 1.0, None),
        (179.356, 1.0, 1.62135),  # 20
        (63.1, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634236A/embodiment-8")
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
