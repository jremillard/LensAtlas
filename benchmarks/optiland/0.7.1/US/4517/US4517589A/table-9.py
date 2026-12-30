"""Reproduction lens, 7 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (68.003, 9.66, 1.6968),  # 1
    (245.74, 0.16, None),
    (42.874, 13.21, 1.713),
    (295.68, 7.49, 1.62588),
    (25.101, 27.91, None),  # 5
    (-29.239, 6.48, 1.69895),
    (930.09, 12.28, 1.72),
    (-47.933, 1.08, None),
    (833.26, 7.03, 1.713),
    (-83.315, 0.77, None),  # 10
    (-1930.3, 5.64, 1.6968),
    (-147.95, 25.79, None),
    (INF, 37.84, 1.51633),
    (INF, 8.18425, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4517589A/table-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
