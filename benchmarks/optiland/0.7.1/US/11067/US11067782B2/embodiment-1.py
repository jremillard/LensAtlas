"""US11067782B2/embodiment-1: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (13.7504, 3.53, 1.43875),  # 1
    (199.538, 0.2264, None),
    (10.1954, 4.17, 1.43875),
    (-70.4239, 2.9001, 1.51633),
    (5.268, 5.7114, None),  # 5
    (-7.2434, 4.4901, 1.51633),
    (9.1339, 4.81, 1.43875),
    (-12.8039, 1.6867, None),
    (18.4565, 4.4811, 1.43875),
    (-14.7946, 0.2005, None),  # 10
    (18.6353, 2.8103, 1.43875),
    (-125.8891, 0.2002, None),
    (10.5755, 3.4801, 1.497),
    (-12.1766, 4.2209, 1.61336),
    (8.3986, 3.7115, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/embodiment-1")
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
