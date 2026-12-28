"""US5159492A/table-1: microscope objective, 4 elements, 60 mm, NA 0.04167. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 5.0003

ROWS = [  # radius, thickness, index
    (8.0, 5.7, 1.454404),  # 1
    (-5.786, 0.23, None),
    (-5.286, 0.7, 1.488346),
    (14.539, 22.95, None),
    (-3.755, 1.45, 1.488346),  # 5
    (-27.3, 4.0, None),
    (563.227, 0.9, 1.488346),
    (-6.182, 9.11558, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5159492A/table-1")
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
