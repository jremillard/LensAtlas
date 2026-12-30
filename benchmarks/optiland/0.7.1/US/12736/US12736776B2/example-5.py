"""Wide-angle lens, 8 elements, 4.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.017, 0.625, 1.497),  # 1
    (6.068, 0.1, None),
    (7.997, 0.22, 1.68),
    (4.838, 0.1, None),
    (5.776, 0.316, 1.535),  # 5
    (33.039, 0.376, None),
    (-166.972, 0.222, 1.65),
    (-186.188, 0.206, None),
    (-7.1, 0.257, 1.535),
    (-7.169, 0.161, None),  # 10
    (3.534, 0.29, 1.614),
    (2.568, 0.188, None),
    (6.442, 0.43, 1.544),
    (-3.499, 0.741, None),
    (21.814, 0.36, 1.535),  # 15
    (1.568, 0.2, None),
    (INF, 0.11, 1.517),
    (INF, 0.597, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12736776B2/example-5")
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
