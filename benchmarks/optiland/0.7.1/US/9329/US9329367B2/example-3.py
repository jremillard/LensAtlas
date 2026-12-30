"""Zoom lens, 17 elements, 7.72 to 116.38 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d15, d18, d36
    1: (1.5, 61.478, 4.3866, 1.006866),
    2: (43.4336, 13.9118, 10.0193, 1.017485),
    3: (63.0226, 3.3433, 0.9996, 1.062428),
}


def rows(d7, d15, d18, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (-1306.363, 1.5, 1.816),  # 1
        (58.982, 10.92, 1.603),
        (-312.631, 0.5, None),
        (73.414, 8.98, 1.43875),
        (-248.332, 0.5, None),  # 5
        (63.005, 5.82, 1.43875),
        (238.282, d7, None),
        (187.445, 1.5, 1.90366),
        (17.209, 4.05, None),
        (-111.857, 1.5, 1.713),  # 10
        (58.598, 0.5, None),
        (26.872, 3.49, 1.92286),
        (-617.733, 1.38, None),
        (-48.744, 1.5, 1.651),
        (80.507, d15, None),  # 15
        (-25.22, 1.5, 1.51742),
        (40.077, 1.68, 1.92286),
        (81.584, d18, None),
        (INF, 0.5, None),
        (INF, 0.8, 1.51633),  # 20
        (INF, 0.5, None),
        (355.526, 3.34, 1.497),
        (-25.697, 0.5, None),
        (59.839, 2.75, 1.43875),
        (-62.483, 0.5, None),  # 25
        (30.174, 4.22, 1.497),
        (-28.556, 1.5, 1.834),
        (124.014, 1.32, None),
        (16.661, 3.13, 1.43875),
        (56.477, 8.77, None),  # 30
        (16.873, 3.51, 1.72047),
        (9.265, 3.81, None),
        (21.288, 2.38, 1.48749),
        (-47.778, 11.1, None),
        (INF, 2.7, 1.49782),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9329367B2/example-3")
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
