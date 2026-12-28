"""US5235465A/table-1: microscope objective, 11 elements, 6 mm, NA 0.41667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 4.9968

ROWS = [  # radius, thickness, index
    (-4.9307, 10.0, 1.488346),  # 1
    (-9.8859, 0.05, None),
    (14.527, 1.619, 1.454404),
    (-1338.191, 14.245, None),
    (-97.5948, 0.9, 1.488346),  # 5
    (5.0839, 0.05, None),
    (4.5562, 3.0, 1.454404),
    (-6.0915, 0.186, None),
    (-5.1468, 0.9, 1.488346),
    (5.0603, 0.05, None),  # 10
    (4.7863, 2.575, 1.454404),
    (-8.74, 0.05, None),
    (7.5628, 1.914, 1.454404),
    (-6.6882, 0.05, None),
    (-6.2226, 0.9, 1.488346),  # 15
    (2.5485, 0.442, None),
    (2.816, 2.16, 1.454404),
    (-3.8063, 0.081, None),
    (-3.3092, 3.405, 1.488346),
    (-5.051, 0.05, None),  # 20
    (1.5032, 1.874, 1.488346),
    (0.4995, 0.49937, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5235465A/table-1")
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
