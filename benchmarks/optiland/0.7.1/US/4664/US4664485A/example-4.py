"""Camera finder eyepiece with adjustable focus (-3 to +1 diopters), 3 elements. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (6.1, 0.9),
    2: (4.0, 3.0),
    3: (1.7, 5.3),
}


def rows(d2, d4):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, 80.0, 1.51633),  # 1
        (INF, d2, None),
        (-41.05, 1.2, 1.68893),
        (95.17, d4, None),
        (61.74, 3.2, 1.713),  # 5
        (-69.1, 0.2, None),
        (88.02, 2.0, 1.713),
        (-220.5, 15.0, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4664485A/example-4")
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
radius, thickness, index = table[4]
out["element_3"] = focal_length(build([(radius, thickness, index), (table[5][0], 0.0, None)]))
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
