"""US3583789A/table-8: microscope objective, 5 elements, 16.517 mm, NA 0.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 2.964

ROWS = [  # radius, thickness, index
    (39.12, 2.48, 1.514),  # 1
    (-18.72, 0.4, None),
    (15.84, 1.84, 1.751),
    (7.44, 3.04, 1.514),
    (80.16, 23.84, None),  # 5
    (31.92, 2.48, 1.72),
    (-12.72, 0.02, None),
    (-12.0, 1.52, 1.62),
    (17.04, 10.16, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3583789A/table-8")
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
