"""US5144475A/table-5: microscope objective, 5 elements, 15 mm, NA 0.16667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 4.9993

ROWS = [  # radius, thickness, index
    (8.885, 5.0, 1.454404),  # 1
    (-9.823, 1.0, None),
    (-6.91, 3.7, 1.488346),
    (3.825, 0.1, None),
    (3.392, 5.0, 1.454404),  # 5
    (-3.333, 0.1, None),
    (-2.988, 4.4, 1.488346),
    (-9.955, 0.1, None),
    (4.475, 4.25, 1.454404),
    (2.578, 2.00205, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5144475A/table-5")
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
