"""US10884229B2/objective-3: microscope objective, 17 elements, 1.802 mm, NA 1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.2258

ROWS = [  # radius, thickness, index
    (5.8878, 4.3375, 1.738),  # 1
    (22.079, 1.0, 1.51633),
    (5.4713, 1.1, None),
    (-16.1481, 1.0, 1.755),
    (3.3075, 1.7, None),  # 5
    (-2.3315, 1.0, 1.63775),
    (10.1104, 5.3476, 1.56907),
    (-5.1902, 0.15, None),
    (28.8995, 1.0, 1.755),
    (8.0374, 3.7776, 1.43875),  # 10
    (-12.8304, 0.15, None),
    (13.8019, 1.1, 1.755),
    (6.7513, 4.9349, 1.43875),
    (-12.9929, 1.2, 1.755),
    (-38.3223, 0.15, None),  # 15
    (10.2507, 4.9604, 1.43875),
    (-12.289, 1.3, 1.63775),
    (9.3615, 5.5296, 1.43875),
    (-12.0693, 0.15, None),
    (34.6539, 2.0636, 1.43875),  # 20
    (-26.7162, 0.15, None),
    (15.1633, 2.7388, 1.56907),
    (-57.0411, 0.15, None),
    (2.758, 3.2449, 1.804),
    (2.5256, 0.4895, 1.51633),  # 25
    (INF, 0.1502, 1.51495),
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10884229B2/objective-3")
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
