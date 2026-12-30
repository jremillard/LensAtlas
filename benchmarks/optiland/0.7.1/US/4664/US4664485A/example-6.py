"""Camera finder eyepiece with adjustable focus (-3 to +1 diopters), 4 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10
    1: (7.3, 0.7),
    2: (4.2, 3.8),
    3: (0.7, 7.3),
}


def rows(d8, d10):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 1.5, 1.49171),  # 1
        (INF, 0.1, None),
        (INF, 6.4, 1.65844),
        (-66.41, 1.6, None),
        (INF, 81.04, 1.51633),  # 5
        (INF, 1.6, None),
        (88.95, 2.0, 1.51633),
        (313.57, d8, None),
        (339.15, 1.2, 1.72825),
        (33.81, d10, None),  # 10
        (33.99, 4.0, 1.713),
        (-133.35, 15.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4664485A/example-6")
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
radius, thickness, index = table[2]
out["element_2"] = focal_length(build([(radius, thickness, index), (table[3][0], 0.0, None)]))
radius, thickness, index = table[6]
out["element_4"] = focal_length(build([(radius, thickness, index), (table[7][0], 0.0, None)]))
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
