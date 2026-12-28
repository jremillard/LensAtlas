"""US5144475A/table-1: microscope objective, 6 elements, 15 mm, NA 0.16667. Optiland 0.7.1.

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
    (7.425, 5.0, 1.454404),  # 1
    (-7.4, 0.55, None),
    (-5.87, 3.6, 1.488346),
    (3.272, 0.1, None),
    (2.855, 2.1, 1.454404),  # 5
    (-4.168, 0.1, None),
    (-3.578, 5.0, 1.488346),
    (8.64, 0.1, None),
    (2.5, 2.9, 1.488346),
    (-4.63, 0.13, None),  # 10
    (-2.01, 0.9, 1.488346),
    (12.156, 2.01299, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5144475A/table-1")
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
