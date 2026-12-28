"""US10324269B2/objective-2: microscope objective, 14 elements, 3 mm, NA 1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius, thickness, index
    (7.3961, 2.536, 1.80518),  # 1
    (12.0, 0.5, None),
    (10.3549, 3.461, 1.7725),
    (3.4655, 4.37, None),
    (-3.8526, 0.597, 1.63775),  # 5
    (13.6512, 5.523, 1.43875),
    (-6.4418, 0.15, None),
    (34.4139, 4.759, 1.43875),
    (-12.1423, 0.25, None),
    (48.0863, 0.475, 1.63775),  # 10
    (8.2794, 6.542, 1.43875),
    (-14.1108, 0.523, 1.63775),
    (-45.2348, 0.283, None),
    (10.1926, 4.357, 1.43875),
    (75.5769, 0.523, 1.738),  # 15
    (8.042, 7.37, 1.43875),
    (-12.6465, 0.15, None),
    (7.2578, 1.597, 1.883),
    (10.0, 0.1, None),
    (3.4989, 4.088, 1.883),  # 20
    (2.9657, 0.6, 1.51633),
    (INF, 0.143, 1.51495),
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10324269B2/objective-2")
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
