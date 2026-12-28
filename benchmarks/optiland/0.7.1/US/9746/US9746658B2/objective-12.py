"""US9746658B2/objective-12: microscope objective, 17 elements, 9 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16.2

ROWS = [  # radius, thickness, index
    (254.1359, 0.983, 1.497),  # 1
    (31.4348, 3.163, None),
    (-37.0824, 0.8, 1.497),
    (80.8182, 9.354, None),
    (65.0281, 3.191, 1.6779),  # 5
    (-82.3763, 0.1, None),
    (20.2331, 12.197, 1.738),
    (45.2675, 0.8, 1.48749),
    (11.708, 7.272, None),
    (-15.3887, 0.8, 1.63775),  # 10
    (-44.9455, 0.1, None),
    (-45.0258, 5.812, 1.497),
    (-11.2096, 0.8, 1.63775),
    (-22.3981, 0.2, None),
    (46.3046, 10.337, 1.43875),  # 15
    (-14.342, 0.8, 1.63775),
    (-27.6315, 0.1, None),
    (38.5327, 10.948, 1.43875),
    (-19.583, 0.8, 1.63775),
    (80.5777, 8.491, 1.43875),  # 20
    (-24.57, 0.1, None),
    (28.0702, 2.94, 1.497),
    (55.323, 0.1, None),
    (19.4778, 3.754, 1.603),
    (20.8962, 0.1, None),  # 25
    (12.776, 3.652, 1.6779),
    (16.8701, 1.258, None),
    (13.0211, 9.891, 1.883),
    (9.8587, 1.39, None),
    (INF, 0.15, 1.521),  # 30
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9746658B2/objective-12")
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
