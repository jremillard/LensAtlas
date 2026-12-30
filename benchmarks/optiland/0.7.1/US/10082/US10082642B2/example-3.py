"""Camera lens, 7 elements, 1.09 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.055  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.6177, 0.3006, 1.43875),  # 1
    (0.7505, 0.4438, None),
    (-2.8257, 0.2, 2.001),
    (0.9667, 0.2745, None),
    (1.0667, 0.8659, 1.95375),  # 5
    (0.5, 0.635, 1.72151),
    (-2.3753, 0.05, None),
    (INF, 0.0855, None),
    (1.1679, 0.8487, 1.43875),
    (-1.0925, 0.2, None),  # 10
    (-4.8806, 0.4, 1.48749),
    (-0.6721, 0.2, 2.001),
    (-1.5904, 0.2, None),
    (INF, 1.5, 1.5592),
    (INF, 1.5, 1.5592),  # 15
    (INF, 0.3, 1.51633),
    (INF, -0.044194, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10082642B2/example-3")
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
