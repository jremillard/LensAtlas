"""Zoom lens, 6 elements, 1 to 1.217 mm, f/1.3. Optiland 0.7.1.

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
    1: (5.497, 0.058, 0.8443147),
    2: (5.011, 0.545, 0.8603098),
    3: (4.524, 1.032, 0.8853836),
}


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.316, 0.286, 1.589),  # 1
        (1.96, d2, None),
        (5.234, 0.458, 1.589),
        (-7.49, d4, None),
        (2.434, 0.344, 1.589),  # 5
        (33.38, 0.014, None),
        (1.507, 0.558, 1.589),
        (INF, 0.106, None),
        (-5.485, 0.573, 1.785),
        (0.888, 0.129, None),  # 10
        (3.8, 0.315, 1.691),
        (-1.722, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3942874A/example-2")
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
