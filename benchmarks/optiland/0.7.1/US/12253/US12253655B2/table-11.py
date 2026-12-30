"""Miniature camera lens, 5 elements, 7.12 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.836, 0.03403, -0.00462, 0.01429, -0.02461, 0.02814, -0.02067, 0.00926, -0.0023, 0.00024),
    2: (-99.0, -0.1033, 0.2171, -0.1575, -0.08539, 0.2858, -0.2752, 0.1394, -0.03746, 0.00423),
    3: (-14.72, -0.1602, 0.3275, -0.07152, -0.6963, 1.386, -1.339, 0.7339, -0.2187, 0.02763),
    4: (-3.497, -0.05053, 0.1691, 0.00728, -0.3005, 0.03859, 0.9784, -1.562, 1.005, -0.2427),
    5: (-2.347, -0.02593, 0.03578, 0.00629, -0.2847, 0.8831, -1.465, 1.311, -0.5899, 0.1039),
    6: (-99.0, 0.02564, 0.04207, 0.01071, -0.1457, 0.3336, -0.459, 0.3544, -0.1389, 0.02144),
    7: (-0.2986, -0.02067, 0.04781, -0.1185, 0.203, -0.2174, 0.1472, -0.06125, 0.01416, -0.00138),
    8: (-1.913, 0.0391, 0.00669, -0.2199, 0.3529, -0.2799, 0.1314, -0.03727, 0.00594, -0.00041),
    9: (-2.099, 0.2205, -0.1752, -0.1833, 0.4162, -0.3269, 0.14, -0.03467, 0.00467, -0.00027),
    10: (-1.624, 0.147, -0.1433, 0.02892, 0.03789, -0.03305, 0.01227, -0.00248, 0.00027, -1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.838, 1.194, 1.54),  # 1
    (-30.912, 0.1, None),
    (13.82, 0.25, 1.66),
    (3.039, 1.454, None),
    (-3.717, 0.286, 1.54),  # 5
    (-13.602, 1.04, None),
    (-4.206, 0.673, 1.66),
    (-2.223, 0.181, None),
    (-1.858, 0.402, 1.54),
    (-4.295, 0.365, None),  # 10
    (INF, 0.11, None),
    (INF, 0.345, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12253655B2/table-11")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
