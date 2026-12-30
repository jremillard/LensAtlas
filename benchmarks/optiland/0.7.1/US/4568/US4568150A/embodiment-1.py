"""Zoom lens, 13 elements, 70.019 to 203.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (3.253, 34.766, 16.055, 45.041946),
    2: (32.663, 17.756, 3.655, 45.041879),
    3: (43.108, 0.186, 10.78, 45.043388),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (144.9108, 2.8, 1.80518),  # 1
        (68.2361, 6.6, 1.61272),
        (-5481.992, 0.2, None),
        (89.3518, 4.7, 1.61272),
        (11352.4996, d5, None),  # 5
        (648.1213, 1.5, 1.713),
        (40.1579, 4.2, None),
        (-45.2768, 1.5, 1.713),
        (45.7879, 3.4, 1.84666),
        (-6737.4941, d10, None),  # 10
        (112.8992, 5.8, 1.51633),
        (-32.3291, 1.5, 1.7552),
        (-57.1632, d13, None),
        (INF, 1.0, None),
        (24.5802, 5.6126, 1.50048),  # 15
        (185.4, 2.2118, None),
        (-118.4028, 2.0078, 1.8061),
        (-1060.6686, 19.216, None),
        (148.6683, 3.6148, 1.51742),
        (-38.31, 5.256, None),  # 20
        (-18.8457, 3.0815, 1.7725),
        (-146.5229, 13.4117, None),
        (90.1033, 4.1132, 1.51112),
        (-194.402, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4568150A/embodiment-1")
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
