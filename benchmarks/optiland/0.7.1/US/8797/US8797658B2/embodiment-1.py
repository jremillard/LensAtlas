"""Miniature camera lens, 3 elements, 2.93 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.15944, -0.052788, 0.0084006, -0.45196, 0.56291, -1.1091, 0.0),
    2: (0.0, -0.10051, -0.41312, 1.606, -6.6678, 8.7427, 0.0),
    4: (0.35249, -0.12622, 0.57672, -1.1376, 4.069, -13.669, 15.263),
    5: (1.9623, -0.37487, 1.0474, -0.97938, 0.42627, 0.3653, -0.34007),
    6: (-4.0891, -0.23101, 0.16527, -0.064175, 0.009487, 0.0012034, -0.00046992),
    7: (-2.2901, -0.2907, 0.18767, -0.082304, 0.017383, -0.00070247, -0.0002982),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.286, 0.493, 1.544),  # 1
    (100.0, 0.011, None),
    (INF, 0.458, None),
    (-1.147, 0.606, 1.607),
    (-2.449, 0.342, None),  # 5
    (0.963, 0.459, 1.544),
    (1.083, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.512, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797658B2/embodiment-1")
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
