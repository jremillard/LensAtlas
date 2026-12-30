"""Miniature camera lens, 6 elements, 4.289 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.34682, -0.027606919, 0.008509044, -0.011110929, 0.010178904, -0.006718295, 0.004850381, -0.000932953),
    2: (5.715, -0.02530766, -0.04528157, 0.038356043, 0.002427151, -0.011850416, 0.005256035, -0.004020677),
    3: (2.4306, 0.019108329, -0.047074336, 0.002552782, 0.038096499, -0.027812169, 0.000231505, 0.001642164),
    4: (-2171.7, -0.034000188, 0.02075544, -0.12321196, 0.070507979, 0.010685469, -0.016036897, 0.00233759),
    5: (28.877, -0.10390783, 0.011321976, -0.045775435, -0.038221512, 0.087546056, -0.031155506, -0.000185125),
    6: (-10.788, -0.010130212, 0.026039013, -0.13962641, 0.19822159, -0.12892913, 0.03172498, -0.001261215),
    7: (-179.45, 0.009280776, -0.022031183, 0.061803221, -0.054771873, 0.001931951, 0.027001191, -0.012187746),
    8: (35783.0, -0.003270579, -0.069551688, 0.13014906, -0.097170922, 0.04215416, -0.006719258, 1.95731e-05),
    9: (-31.788, 0.15671505, -0.29611868, 0.38968381, -0.43866956, 0.30551214, -0.11586693, 0.01796131),
    10: (13.764, -0.113443, 0.21188941, -0.26271801, 0.17396279, -0.065220426, 0.0127, -0.000963),
    11: (-20.031, -0.113443, 0.03024225, -0.003243407, 0.00011642, 4.95e-05, 1.92e-06, -1.61e-06),
    12: (-20.186, -0.13897143, 0.01609616, -0.002679019, 0.000176892, 2.75e-06, -6.61e-07, -4.47e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.64, 0.228, 1.390763),  # 1
    (3.122, 0.032, None),
    (2.804, 0.921, 1.637201),
    (19.348, 0.121, None),
    (7.111, 0.238, 1.679277),  # 5
    (3.047, 0.214, None),
    (8.571, 0.223, 2.03215),
    (-225.756, 0.636, None),
    (-2.775, 0.368, 1.619438),
    (-7.214, 0.041, None),  # 10
    (1.915, 0.732, 2.077083),
    (1.975406, 0.776, None),
    (INF, 0.21, 1.5168),
    (INF, 0.769, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564399B2/embodiment-2")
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
