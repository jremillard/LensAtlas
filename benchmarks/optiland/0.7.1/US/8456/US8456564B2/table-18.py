"""Miniature camera lens, 5 elements, 2.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2543, -0.04666, -0.4372, 1.882, -2.935, -10.91, 31.48, -25.01, 9.604, 2.944),
    3: (5.892, 0.04011, -0.2151, 3.239, -11.71, 3.209, 54.92, 0.0, 13.66, -30.19),
    4: (-121.3, -0.652, 0.642, -5.189, 3.2, 14.15, -8.26, -111.0, -78.29, -239.5),
    5: (-100000000000.0, 0.08052, -0.1043, 0.04587, 0.002467, -0.00727, -0.001161, 0.001061, 0.0001707, -8.488e-05),
    6: (-1.27, 0.1413, -0.02039, -0.002146, 0.0001936, 0.0003325, -4.6e-05, 0.0, 0.0, 0.0),
    9: (-10000000.0, 0.2237, -0.3293, 0.1519, -0.01753, -0.004949, 0.0005386, 0.0002683, 2.957e-05, -1.897e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.868, 0.35, 1.487),  # 1
    (INF, 0.444, 1.589),
    (5.0, 0.387, None),
    (-4.066, 1.249, 1.589),
    (-194.882, 0.16, None),  # 5
    (-2.159, 0.05, 1.574),
    (INF, 0.3, 1.514),
    (INF, 0.18, 1.574),
    (6.243, 0.058, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456564B2/table-18")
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
