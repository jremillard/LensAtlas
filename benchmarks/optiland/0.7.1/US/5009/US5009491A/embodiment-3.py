"""Zoom lens, 10 elements, 9.2 to 17.8 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (18.468, 1.418, 0.09733294),
    2: (8.989, 6.315, 0.09741656),
    3: (2.8, 12.5, 0.09787915),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-169.427, 1.0, 1.5168),  # 1
        (11.748, 1.7, 1.80518),
        (14.625, d3, None),
        (-101.659, 1.0, 1.80518),
        (42.927, 3.0, 1.5168),  # 5
        (-19.991, 0.1, None),
        (15.56, 3.2, 1.5168),
        (-103.409, d8, None),
        (INF, 1.4, None),
        (7.424, 2.1, 1.717),  # 10
        (13.882, 1.0, None),
        (1700.275, 1.8, 1.7552),
        (6.579, 2.1, None),
        (-111.629, 2.1, 1.67),
        (-12.356, 0.1, None),  # 15
        (10.914, 1.9, 1.67),
        (45.488, 1.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
