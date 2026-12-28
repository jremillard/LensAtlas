"""US10054779B2/embodiment-2: microscope objective, 11 elements, 27.979 mm, NA 0.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 20.1449

ROWS = [  # radius, thickness, index
    (27.406, 4.0, 1.43985),  # 1
    (98.743, 0.1, None),
    (16.944, 4.0, 1.59667),
    (30.473, 2.0, 1.64132),
    (8.636, 6.0, 1.43985),  # 5
    (41.795, 1.5, None),
    (-45.035, 4.8, 1.77621),
    (-12.531, 3.0, 1.61664),
    (10.799, 2.6, None),
    (60.781, 2.0, 1.64132),  # 10
    (9.286, 7.0, 1.59446),
    (-17.317, 2.0, None),
    (-10.587, 6.0, 1.82017),
    (-12.437, 0.1, None),
    (22.449, 4.0, 1.59446),  # 15
    (-2208.291, 0.1, None),
    (11.02, 4.0, 1.4996),
    (8.993, 14.35219, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10054779B2/embodiment-2")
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
