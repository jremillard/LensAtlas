"""US3583789A/table-10: microscope objective, 6 elements, 6.917 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 8.9858

ROWS = [  # radius, thickness, index
    (20.48, 4.16, 1.514),  # 1
    (-10.96, 3.12, 1.749),
    (-40.56, 0.48, None),
    (20.16, 3.76, 1.514),
    (-12.24, 1.52, 1.72),  # 5
    (-69.2, 0.48, None),
    (10.72, 2.48, 1.514),
    (78.72, 0.24, None),
    (5.36, 7.2, 1.62),
    (6.32, 0.56, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3583789A/table-10")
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
