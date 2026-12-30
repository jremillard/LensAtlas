"""Zoom lens, 13 elements, 1 to 5.583 mm, f/1.45 to 1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19, d27
    1: (0.1715, 2.2136, 0.9631, 0.681282),
    2: (1.4622, 0.923, 0.7564, 0.888501),
    3: (2.1882, 0.197, 1.1658, 0.480189),
}


def rows(d5, d10, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (9.404, 0.1506, 1.80518),  # 1
        (3.484, 0.6131, 1.51633),
        (-8.34, 0.0161, None),
        (2.766, 0.398, 1.65844),
        (10.898, d5, None),  # 5
        (-27.741, 0.086, 1.834),
        (1.096, 0.3046, None),
        (-1.523, 0.086, 1.51633),
        (1.523, 0.2796, 1.84666),
        (-28.748, d10, None),  # 10
        (3.494, 0.2366, 1.62004),
        (12.424, 0.1613, None),
        (INF, 0.2151, None),
        (4.301, 0.4302, 1.61484),
        (-2.172, 0.311, None),  # 15
        (-1.47, 0.1076, 1.80518),
        (-5.63, 0.0161, None),
        (1.451, 0.3227, 1.60311),
        (1.709, d19, None),
        (3.293, 0.086, 1.84666),  # 20
        (1.726, 0.13, None),
        (4.183, 0.3442, 1.49831),
        (-2.428, 0.0161, None),
        (1.676, 0.3872, 1.60311),
        (-63.708, 0.5378, None),  # 25
        (INF, 0.6453, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009492A/example-3")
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
