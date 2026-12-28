"""US5235465A/table-3: microscope objective, 11 elements, 6 mm, NA 0.41667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 4.9991

ROWS = [  # radius, thickness, index
    (-4.8104, 10.0, 1.488346),  # 1
    (-10.0548, 0.05, None),
    (12.191, 1.591, 1.488346),
    (50.2595, 11.113, None),
    (-4922.113, 0.9, 1.488346),  # 5
    (5.8344, 0.414, None),
    (5.4841, 3.286, 1.454404),
    (-7.2507, 0.21, None),
    (-6.1443, 0.9, 1.488346),
    (6.4636, 0.05, None),  # 10
    (5.8948, 2.764, 1.454404),
    (-10.7294, 0.05, None),
    (9.4355, 2.03, 1.454404),
    (-8.6648, 0.05, None),
    (-8.1467, 0.9, 1.488346),  # 15
    (2.9185, 0.084, None),
    (3.0536, 2.576, 1.454404),
    (-4.3454, 0.091, None),
    (-3.9558, 5.25, 1.488346),
    (-15.9784, 0.05, None),  # 20
    (1.5595, 2.15, 1.488346),
    (0.6642, 0.49887, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5235465A/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
