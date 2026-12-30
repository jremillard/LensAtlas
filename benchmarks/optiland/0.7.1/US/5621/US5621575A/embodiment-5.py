"""Camera lens, 7 elements, 100 mm, f/4.08. Optiland 0.7.1.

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
    (49.019, 4.09, 1.60183),  # 1
    (31.749, 18.18, None),
    (49.215, 18.57, 1.57441),
    (-36.055, 9.09, 1.58258),
    (55.072, 10.23, None),  # 5
    (77.657, 16.19, 1.84979),
    (-39.517, 8.92, 1.73751),
    (79.522, 1.76, None),
    (153.97, 8.75, 1.75192),
    (-76.215, 27.27, None),  # 10
    (-36.73, 4.09, 1.60231),
    (-80.674, 45.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5621575A/embodiment-5")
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
