"""Projection zoom lens, 5 elements, 21.88 to 24.07 mm, f/2.4 to 2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d10, d13
    1: (31.93, 23.29, 0.006090776),
    2: (27.23, 24.71, 0.008071218),
    3: (32.65, 23.29, 0.006482513),
    4: (27.95, 24.71, 0.008545132),
}


def rows(d2, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (128.5493, 1.4, 1.67003),  # 1
        (22.8607, d2, None),
        (224.2986, 3.54, 1.7725),
        (-41.6267, 0.2, None),
        (17.4353, 6.58, 1.67003),  # 5
        (32.9717, 4.56, None),
        (-33.1782, 6.21, 1.80518),
        (17.7664, 0.44, None),
        (29.8904, 4.13, 1.7725),
        (-20.716, d10, None),  # 10
        (INF, 1.05, 1.5168),
        (INF, 0.69, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9122043B2/example-3")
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
