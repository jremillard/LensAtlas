"""Zoom lens, 13 elements, 1 to 5.573 mm, f/1.45 to 1.95. Optiland 0.7.1.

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
    1: (0.1687, 2.2055, 0.8464, 0.707345),
    2: (1.4594, 0.9149, 0.5645, 0.989854),
    3: (2.1961, 0.1781, 0.9242, 0.631129),
}


def rows(d5, d10, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (10.129, 0.1506, 1.80518),  # 1
        (3.504, 0.6131, 1.51633),
        (-7.711, 0.0161, None),
        (2.766, 0.398, 1.65844),
        (10.898, d5, None),  # 5
        (-15.961, 0.086, 1.834),
        (1.124, 0.3046, None),
        (-1.538, 0.086, 1.51633),
        (1.538, 0.2796, 1.84666),
        (-836.362, d10, None),  # 10
        (3.614, 0.2366, 1.70154),
        (22.021, 0.1613, None),
        (INF, 0.2151, None),
        (4.298, 0.4302, 1.57099),
        (-2.172, 0.3372, None),  # 15
        (-1.437, 0.1076, 1.80518),
        (-4.832, 0.0161, None),
        (1.443, 0.3227, 1.60311),
        (1.724, d19, None),
        (3.443, 0.086, 1.84666),  # 20
        (1.713, 0.1233, None),
        (4.183, 0.3442, 1.48749),
        (-2.391, 0.0161, None),
        (1.923, 0.3872, 1.60311),
        (-9.909, 0.5378, None),  # 25
        (INF, 0.6453, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009492A/example-1")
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
