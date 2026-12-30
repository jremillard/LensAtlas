"""Miniature camera lens, 5 elements, 3.437 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.4191, 0.1295, -0.02895, -0.11269, 0.38578, -0.59751, 0.45806, -0.18315),
    2: (0.0, -0.064349, 0.18067, -0.23042, 0.15431, -0.82151, 1.3167, -0.63471),
    3: (0.0, -0.0097663, 0.46439, -1.0673, 1.3508, -1.2852, 1.0059, -0.37234),
    4: (171.43, -0.065832, 0.37855, -0.7977, 1.5813, -2.6814, 2.5496, -0.95584),
    5: (21.528, -0.41671, 0.15412, -0.12704, -0.33645, 0.75128, -0.1576, -0.21417),
    6: (-34.732, -0.30036, 0.096782, 0.12859, -0.26323, 0.26222, 0.073456, -0.10761),
    7: (17.568, -0.04233, -0.023339, 0.27348, -0.3088, 0.20072, -0.067597, 0.017929),
    8: (-1.6393, 0.024287, -0.063071, 0.15183, -0.09359, 0.024306, -0.0027843, 0.00010441),
    9: (0.0, -0.42356, 0.47222, -0.32814, 0.14082, -0.034905, 0.0045775, -0.00024612),
    10: (-10.307, -0.17857, 0.14458, -0.077704, 0.025548, -0.0050326, 0.00054269, -2.4233e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3863, 0.557, 1.5439),  # 1
    (10.06405, 0.066, None),
    (-9.83957, 0.24, 1.6614),
    (17.78592, 0.344, None),
    (9.02368, 0.235, 1.6614),  # 5
    (4.88827, 0.162, None),
    (-5.84815, 0.787, 1.5439),
    (-1.2896, 0.475, None),
    (194.68379, 0.36, 1.5439),
    (1.39173, 0.4, None),  # 10
    (INF, 0.3, 1.5168),
    (INF, 0.338, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10642001B2/table-1")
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
