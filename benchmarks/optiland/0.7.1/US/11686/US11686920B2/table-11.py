"""Miniature camera lens, 6 elements, 3.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-7.681703, 0.001478, -0.000152, 1.1e-05),
    2: (0.061406, -0.000781, 7.9e-05, -0.000256),
    3: (0.5422, 0.004871, 0.000294, 0.0),
    4: (-0.211763, 0.003197, -0.000192, 0.0),
    8: (-22.17865, 0.006723, -0.000393, -1.6e-05),
    9: (-2.361881, 0.000913, -0.000116, -4e-06),
    10: (3.825378, -0.003579, 0.000122, 4.9e-05),
    11: (-1.851574, -0.000421, 0.000531, -3.1e-05),
    12: (-1.778214, 0.000251, 6.2e-05, -9e-06),
    13: (0.96103, -0.007494, 0.00069, -3.3e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.604, 0.4, 1.5348),  # 1
    (1.878, 1.625, None),
    (-3.112, 1.562, 1.6612),
    (-4.327, 0.172, None),
    (INF, -0.072, None),  # 5
    (12.201, 1.119, 1.6968),
    (-6.172, 1.342, None),
    (18.042, 1.746, 1.5348),
    (-2.939, 0.1, None),
    (-7.26, 0.593, 1.6612),  # 10
    (6.556, 0.1, None),
    (5.226, 1.649, 1.5348),
    (-38.415, 0.5, None),
    (INF, 0.4, 1.5168),
    (INF, 0.1, None),  # 15
    (INF, 0.4, 1.5168),
    (INF, 2.262, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11686920B2/table-11")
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
