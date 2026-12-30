"""Zoom lens, 6 elements, 1 to 1.216 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d12
    1: (5.53, 0.014, 0.7483326),
    2: (5.102, 0.443, 0.7571305),
    3: (4.516, 1.029, 0.7783217),
}


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (7.072, 0.229, 1.658),  # 1
        (1.972, d2, None),
        (8.596, 0.457, 1.589),
        (-4.856, d4, None),
        (2.137, 0.372, 1.589),  # 5
        (14.894, 0.014, None),
        (1.425, 0.5, 1.589),
        (INF, 0.104, None),
        (-5.597, 0.643, 1.785),
        (0.768, 0.121, None),  # 10
        (4.705, 0.286, 1.691),
        (-1.364, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3942874A/example-1")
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
