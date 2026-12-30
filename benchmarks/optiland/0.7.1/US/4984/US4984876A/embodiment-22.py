"""Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.75 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (11.089, 2.9, 1.6, 2.0, 0.367336),
    2: (5.237, 8.751, 1.516, 2.084, 0.3671581),
    3: (1.0, 12.989, 1.807, 1.793, 0.3676763),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (26.786, 1.3, 1.84666),  # 1
        (17.279, 1.2, None),
        (20.612, 3.9, 1.713),
        (-108.133, d4, None),
        (-49.914, 1.0, 1.713),  # 5
        (9.569, 1.7, None),
        (9.914, 2.3, 1.84666),
        (12.779, d8, None),
        (INF, d9, None),
        (-62.323, 1.9, 1.7725),  # 10
        (-15.759, 0.1, None),
        (8.558, 2.7, 1.7725),
        (-242.796, 0.6, None),
        (-31.879, 4.0, 1.80518),
        (6.669, 1.2, None),  # 15
        (16.482, 2.894, 1.78831),
        (-21.289, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-22")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
