"""Camera lens, 7 elements, 86.86 mm, f/4.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (119.374, 4.0, 1.51633),  # 1
    (51.029, 22.13, None),
    (98.541, 8.27, 1.69895),
    (-348.481, 2.0, None),
    (191.806, 2.7, 1.62299),  # 5
    (32.121, 33.0, None),
    (INF, 25.04, None),
    (50.95, 5.0, 1.51633),
    (72.836, 13.54, None),
    (-165.046, 2.3, 1.834),  # 10
    (65.0, 10.59, 1.51633),
    (-59.089, 0.2, None),
    (246.76, 7.31, 1.51633),
    (-73.89, 185.752156, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303088A/example-2")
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
