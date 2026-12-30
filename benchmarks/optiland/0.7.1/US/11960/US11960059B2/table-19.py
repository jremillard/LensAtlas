"""Miniature camera lens, 5 elements, 4.18 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9399, 0.024067, 0.065314, -0.23773, 0.617, -1.0249, 1.1017, -0.74869, 0.29407, -0.05183),
    2: (34.1798, -0.06977, 0.025891, 0.40836, -1.7475, 4.0287, -5.7947, 5.0738, -2.4679, 0.50856),
    3: (54.5857, -0.089141, 0.28539, -0.33757, 0.37903, -0.64517, 1.1339, -1.3203, 0.85647, -0.23658),
    4: (-99.0, 0.016589, -0.10201, 2.1387, -10.877, 31.392, -55.226, 58.271, -33.745, 8.2136),
    5: (-99.0, -0.20599, 0.30602, -2.5332, 11.867, -34.153, 60.856, -65.7, 39.458, -10.129),
    6: (99.0, -0.14345, 0.0055452, 0.056858, -0.35724, 0.9634, -1.3934, 1.1377, -0.48548, 0.084664),
    7: (99.0, -0.0050858, -0.011638, -0.014137, 0.031278, -0.040568, 0.030044, -0.011973, 0.002417, -0.00019442),
    8: (-4.2391, 0.011653, -0.036481, 0.075923, -0.076015, 0.043627, -0.01455, 0.0027256, -0.00025988, 9.422e-06),
    9: (-9.1558, -0.13384, 0.075993, -0.019341, -0.0022088, 0.0040403, -0.0014807, 0.00026247, -2.3218e-05, 8.2127e-07),
    10: (-11.1349, -0.10948, 0.06927, -0.033707, 0.011068, -0.0023643, 0.00029613, -1.633e-05, -2.3396e-07, 4.6822e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5541, 0.787, 1.55),  # 1
    (12.6542, 0.0891, None),
    (-14.6053, 0.2439, 1.67),
    (6.5104, 0.3835, None),
    (-124.6795, 0.3773, 1.68),  # 5
    (-84.3354, 0.5776, None),
    (-24.6158, 0.608, 1.55),
    (-1.461, 0.3806, None),
    (-3.9367, 0.335, 1.57),
    (1.8468, 0.4566, None),  # 10
    (INF, 0.3, 1.52),
    (INF, 0.355, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11960059B2/table-19")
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
