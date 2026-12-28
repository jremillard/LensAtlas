"""US10948704B2/embodiment-2: microscope objective, 10 elements, 9 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (11.4968, 3.049, 1.74341),  # 1
    (20.9997, 0.731, None),
    (10.7265, 2.646, 1.74435),
    (6.3912, 5.0, None),
    (-8.2723, 1.5, 1.64132),  # 5
    (18.5, 4.943, 1.43986),
    (-10.8229, 0.497, None),
    (15.1109, 5.289, 1.43986),
    (-12.5928, 1.5, 1.64132),
    (13.3079, 7.051, 1.43986),  # 10
    (-18.2379, 2.218, None),
    (18.1688, 3.701, 1.43986),
    (-30.0778, 0.296, None),
    (7.3726, 3.921, 1.43986),
    (8.3753, 0.278, None),  # 15
    (5.5638, 5.316, 1.77621),
    (4.0367, 1.22, None),
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10948704B2/embodiment-2")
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
out["fg1"] = value(build(ROWS[4:17]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:4]).paraxial.f2())
print(json.dumps(out))
