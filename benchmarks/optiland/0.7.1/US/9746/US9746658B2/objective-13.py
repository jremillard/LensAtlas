"""US9746658B2/objective-13: microscope objective, 18 elements, 9 mm, NA 0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 17.1

ROWS = [  # radius, thickness, index
    (255.7418, 1.965, 1.63775),  # 1
    (-59.1028, 1.1, 1.497),
    (25.0136, 5.126, None),
    (-349.2902, 1.1, 1.497),
    (35.6037, 27.324, None),  # 5
    (126.7311, 3.59, 1.63775),
    (-131.0728, 0.1, None),
    (28.8606, 6.936, 1.738),
    (115.6031, 0.88, 1.48749),
    (22.2976, 9.25, None),  # 10
    (-111.6317, 1.1, 1.673),
    (105.6549, 1.358, None),
    (180.4116, 11.427, 1.43875),
    (-20.7309, 1.1, 1.63775),
    (-49.8507, 0.22, None),  # 15
    (73.4579, 16.663, 1.43875),
    (-22.3467, 1.43, 1.63775),
    (-54.2247, 0.11, None),
    (43.0265, 11.13, 1.43875),
    (-89.2116, 1.65, 1.63775),  # 20
    (33.2088, 16.297, 1.43875),
    (-43.0902, 0.11, None),
    (38.6719, 3.752, 1.497),
    (74.2737, 0.11, None),
    (19.065, 5.582, 1.603),  # 25
    (23.8656, 0.11, None),
    (17.8874, 4.866, 1.603),
    (25.0446, 1.191, None),
    (18.6447, 10.924, 1.883),
    (13.0828, 2.027, None),  # 30
    (INF, 0.15, 1.521),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9746658B2/objective-13")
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
