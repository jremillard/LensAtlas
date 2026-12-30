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
    1: (0.155, 1.596899),
    2: (0.135, 1.697976),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (2.752, 0.167, 1.697),  # 1
        (10.49, 0.008, None),
        (1.421, 0.082, 1.697),
        (0.53, 0.387, None),
        (1.34, 0.061, 1.603),  # 5
        (0.58, 0.176, None),
        (1.032, 0.245, 1.717),
        (-9.947, d8, None),
        (INF, 0.221, 1.603),
        (-0.799, 0.101, None),  # 10
        (-0.78, 0.074, 1.805),
        (2.379, 0.069, None),
        (-2.431, 0.169, 1.64),
        (-0.741, 0.008, None),
        (4.377, 0.161, 1.64),  # 15
        (-1.385, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258980A/table-1")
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
