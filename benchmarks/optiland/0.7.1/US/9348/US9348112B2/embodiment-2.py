"""Miniature camera lens, 6 elements, 4.25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0, -0.017, 0.022, -0.02, 0.0),
    2: (0.0, -0.051, 0.129, -0.153, 0.049, 0.0),
    3: (0.0, -0.15, 0.324, -0.337, 0.137, -0.008),
    4: (0.0, -0.185, 0.292, -0.251, 0.087, 0.0),
    5: (0.0, -0.152, 0.038, -0.016, 0.001, 0.0),
    6: (0.0, -0.115, 0.023, -0.013, 0.006, 0.0),
    7: (0.0, -0.032, 0.012, 0.003, -0.001, 0.0),
    8: (0.0, -0.014, 0.015, -0.001, -0.002, 0.0),
    9: (-4.67, -0.042, 0.054, -0.034, 0.011, -0.002),
    10: (-3.188, -0.081, 0.062, -0.033, 0.012, -0.002),
    11: (0.0, -0.071, 0.004, 0.003, -0.001, 0.0),
    12: (-6.364, -0.044, 0.009, -0.002, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.032, 0.593, 1.547),  # 1
    (-55.8755, 0.109, None),
    (3.7856, 0.3, 1.639),
    (1.7117, 0.286, None),
    (3.8935, 0.354, 1.639),  # 5
    (3.3238, 0.1, None),
    (13.9523, 0.576, 1.547),
    (-5.0612, 0.349, None),
    (-1.7112, 0.632, 1.547),
    (-0.9824, 0.1, None),  # 10
    (5.4508, 0.739, 1.547),
    (1.1514, 0.323, None),
    (INF, 0.3, 1.519),
    (INF, 0.848, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9348112B2/embodiment-2")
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
