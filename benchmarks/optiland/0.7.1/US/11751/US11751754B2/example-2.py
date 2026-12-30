"""Endoscope objective, 11 elements, 0.93 to 1.05 mm, f/3.998 to 4.454. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.047  # no value depends on it

POSITIONS = {  # d10, d14
    1: (1.53814, 0.184),
    2: (0.2235, 1.49864),
}


def rows(d10, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.3067, 1.883),  # 1
        (1.2846, 0.4908, None),
        (INF, 0.3067, 1.883),
        (2.8066, 0.7535, None),
        (-6.0044, 0.2461, 1.883),  # 5
        (2.0069, 0.829, 1.80518),
        (-3.0353, 1.25, None),
        (-7.3199, 0.5043, 1.48749),
        (-1.9686, 0.2805, 1.755),
        (-2.3069, d10, None),  # 10
        (2.5702, 0.4382, 1.48749),
        (-3.62, 0.2805, 1.74077),
        (INF, 0.0222, None),
        (INF, d14, None),
        (3.7407, 0.2805, 1.883),  # 15
        (1.6285, 0.2, None),
        (2.2311, 0.9938, 1.51742),
        (-1.8819, 0.2805, 1.95906),
        (-2.327, 0.7326, None),
        (INF, 5.2147, 1.63854),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11751754B2/example-2")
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
