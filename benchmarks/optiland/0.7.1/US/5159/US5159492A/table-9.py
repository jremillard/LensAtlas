"""US5159492A/table-9: microscope objective, 4 elements, 150 mm, NA 0.01667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 5.0031

ROWS = [  # radius, thickness, index
    (6.632, 1.95, 1.454404),  # 1
    (-5.657, 0.15, None),
    (-5.32, 6.0, 1.488346),
    (14.916, 14.27, None),
    (-1.742, 0.9, 1.488346),  # 5
    (2.97, 8.9, None),
    (54.673, 1.7, 1.454404),
    (-6.196, 11.01942, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5159492A/table-9")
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
