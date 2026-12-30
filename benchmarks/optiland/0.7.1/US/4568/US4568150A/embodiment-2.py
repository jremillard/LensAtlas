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
    1: (1.141, 34.231, 18.913, 45.042085),
    2: (32.722, 17.36, 4.203, 45.041355),
    3: (43.856, 0.058, 10.371, 45.042167),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (142.9968, 2.8, 1.80518),  # 1
        (67.9794, 6.6, 1.61272),
        (-6530.3523, 0.2, None),
        (94.0605, 4.7, 1.61272),
        (12155.0599, d5, None),  # 5
        (454.0262, 1.5, 1.713),
        (40.35, 4.2, None),
        (-45.1046, 1.5, 1.713),
        (46.0978, 3.4, 1.84666),
        (-2104.2705, d10, None),  # 10
        (111.8042, 5.8, 1.51633),
        (-32.3806, 1.5, 1.7552),
        (-56.6383, d13, None),
        (INF, 1.0, None),
        (29.2023, 5.5711, 1.50048),  # 15
        (-12111.2296, 2.1862, None),
        (-102.6169, 1.98, 1.8061),
        (771.0715, 19.2054, None),
        (138.6019, 3.5882, 1.51742),
        (-64.0731, 14.8972, None),  # 20
        (-20.304, 1.6732, 1.7725),
        (-91.1372, 5.2036, None),
        (120.8274, 4.0093, 1.51112),
        (-90.7416, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4568150A/embodiment-2")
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
