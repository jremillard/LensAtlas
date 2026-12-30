"""Zoom lens, 8 elements, 1 to 2.78 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (3.87, 0.15, 1.25, 0.9059939),
    2: (2.53, 0.09, 2.65, 0.892886),
    3: (1.48, 0.17, 3.62, 0.8925181),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-41.01, 0.12, 1.785),  # 1
        (-3.98, 0.01, None),
        (-5.4, 0.09, 1.654),
        (1.43, d4, None),
        (2.24, 0.11, 1.697),  # 5
        (-16.57, 0.01, None),
        (1.08, 0.16, 1.697),
        (-3.67, 0.05, 1.785),
        (3.98, d9, None),
        (2.03, 0.05, 1.511),  # 10
        (0.67, d11, None),
        (3.67, 0.22, 1.697),
        (-1.59, 0.06, None),
        (-1.38, 0.09, 1.785),
        (-3.11, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249798A/table-iv")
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
