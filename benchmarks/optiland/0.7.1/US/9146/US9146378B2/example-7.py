"""Miniature camera lens, 3 elements, 0.98 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.1987, -1.2265, 2.0408, -36.093, 0.0, 0.0, 0.0, 0.0),
    2: (-51.392, -2.158, -11.633, 181.04, 0.0, 0.0, 0.0, 0.0),
    4: (-3.7701, -4.7585, 1.4589, -807.01, 19921.0, -94560.0, 0.0, 0.0),
    5: (-4.944, -11.258, 113.34, -1287.1, 9466.9, -22990.0, 0.0, 0.0),
    6: (-1.0998, -5.0724, 20.963, -54.591, 84.302, -66.919, 21.379, -2.9673),
    7: (-5.2427, -1.6137, 4.3583, -7.5428, 4.4368, 4.093, -3.2659, -1.6683),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.427, 0.265, 1.586),  # 1
    (-1.8, -0.008, None),
    (INF, 0.256, None),
    (-0.391, 0.212, 1.586),
    (-0.329, 0.025, None),  # 5
    (0.576, 0.2, 1.614),
    (0.403, 0.2, None),
    (INF, 0.145, 1.517),
    (INF, 0.268, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146378B2/example-7")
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
