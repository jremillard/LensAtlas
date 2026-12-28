"""US12498553B2/example-3: microscope objective, 17 elements, 2 mm, NA 1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.8

ROWS = [  # radius, thickness, index
    (8.581, 9.01, 1.8548),  # 1
    (24.035, 1.33, 1.9037),
    (2.969, 2.18, None),
    (-2.713, 8.01, 1.8548),
    (22.161, 5.07, 1.623),  # 5
    (-7.299, 0.2, None),
    (-31.942, 0.95, 1.691),
    (12.569, 4.83, 1.4388),
    (-8.793, 0.96, 1.7432),
    (-22.711, 0.2, None),  # 10
    (68.478, 2.13, 1.7408),
    (-36.385, 0.2, None),
    (17.813, 6.32, 1.4339),
    (-11.812, 0.95, 1.741),
    (-59.19, 0.2, None),  # 15
    (12.641, 6.73, 1.4339),
    (-21.72, 0.95, 1.7205),
    (-145.94, 0.2, None),
    (10.916, 6.38, 1.4343),
    (-17.353, 0.96, 1.6127),  # 20
    (37.924, 0.3, None),
    (9.178, 2.54, 1.5924),
    (40.868, 0.2, None),
    (2.884, 2.79, 1.9538),
    (2.353, 0.6, 1.54),  # 25
    (INF, 0.04, 1.5148),
    (INF, 0.17, 1.5244),
    (INF, 0.1, 1.5148),
    (INF, 0.00296, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12498553B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
