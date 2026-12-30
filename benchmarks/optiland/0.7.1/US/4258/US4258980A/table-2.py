"""Camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d16
    1: (0.132, 1.368831),
    2: (0.116, 1.469561),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (1.976, 0.154, 1.517),  # 1
        (10.526, 0.007, None),
        (0.794, 0.07, 1.678),
        (0.401, 0.203, None),
        (2.113, 0.056, 1.487),  # 5
        (0.717, 0.182, None),
        (0.878, 0.193, 1.755),
        (4.104, d8, None),
        (INF, 0.193, 1.64),
        (-0.69, 0.085, None),  # 10
        (-0.591, 0.053, 1.805),
        (2.583, 0.066, None),
        (-1.341, 0.14, 1.658),
        (-0.61, 0.007, None),
        (3.089, 0.193, 1.697),  # 15
        (-1.236, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258980A/table-2")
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
print(json.dumps(out))
