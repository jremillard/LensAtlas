"""Zoom lens, 12 elements, 102.5 to 292.04 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d17, d22
    1: (8.26, 28.24, 3.1, 27.03, 42.173831),
    2: (31.98, 16.14, 14.02, 18.86, 50.329369),
    3: (56.66, 6.44, 22.49, 1.98, 67.230243),
}


def rows(d5, d9, d14, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (156.793, 2.6, 1.80518),  # 1
        (88.242, 7.2, 1.48749),
        (-210.753, 0.2, None),
        (63.077, 4.8, 1.48749),
        (166.86, d5, None),  # 5
        (-92.826, 1.4, 1.83481),
        (29.604, 2.4, None),
        (35.14, 3.8, 1.78472),
        (859.732, d9, None),
        (INF, 8.5, None),  # 10
        (-179.282, 1.8, 1.84666),
        (89.259, 2.5, None),
        (105.962, 5.3, 1.62374),
        (-37.805, d14, None),
        (38.427, 6.5, 1.48749),  # 15
        (-38.48, 1.4, 1.834),
        (-89.953, d17, None),
        (-534.328, 1.2, 1.83481),
        (50.749, 1.3, None),
        (-231.829, 1.1, 1.83481),  # 20
        (22.982, 3.2, 1.76182),
        (384.995, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241421A/example-2")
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
