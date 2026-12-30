"""Camera lens, 8 elements, 98.672 to 100 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # d11, d15
    1: (5.88, 51.87626),
    2: (10.59, 45.21843),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (71.0, 8.24, 1.713),  # 1
        (298.0, 0.12, None),
        (38.382, 11.76, 1.67),
        (69.065, 2.94, None),
        (126.921, 3.76, 1.733),  # 5
        (30.84, 17.65, None),
        (-44.129, 2.35, 1.6645),
        (99.881, 7.06, 1.67),
        (-199.402, 0.24, None),
        (96.485, 5.88, 1.7106),  # 10
        (-46.007, d11, None),
        (-33.648, 3.29, 1.5762),
        (-61.806, 0.12, None),
        (-225.224, 5.88, 1.6935),
        (-89.867, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4214814A/embodiment-3")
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
