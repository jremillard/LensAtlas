"""Camera lens, 9 elements, 30.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (1.0, 37.001303),
    2: (11.86, 37.001569),
    3: (22.63, 37.000879),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (38.001, 3.29, 1.80518),  # 1
        (91.981, 0.1, None),
        (38.242, 1.5, 1.7725),
        (12.571, 15.0, None),
        (29.83, 6.39, 1.7725),  # 5
        (-18.128, 1.4, 1.53172),
        (71.064, 5.32, None),
        (-21.452, 1.94, 1.74),
        (44.331, 1.16, None),
        (-216.306, 3.07, 1.6968),  # 10
        (-20.697, 0.3, None),
        (49.175, 2.95, 1.7725),
        (-48.49, d13, None),
        (-127.799, 1.5, 1.8044),
        (39.069, 0.98, None),  # 15
        (60.964, 3.42, 1.58144),
        (-45.244, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715118B2/embodiment-3")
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
