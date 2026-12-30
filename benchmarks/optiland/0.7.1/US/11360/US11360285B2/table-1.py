"""Miniature camera lens, 6 elements, 1.137 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.007776, -0.00031, -1.7e-05, 0.0),
    4: (0.0, 0.008257, 0.000568, 0.000965, 0.0),
    5: (0.0, -0.01791, -0.0007, 0.0, 0.0),
    6: (0.0, 0.004021, 0.000687, 0.0, 0.0),
    10: (0.0, 0.02334, -0.02677, 0.005554, 0.0004),
    11: (0.0, -0.0048, -0.00216, 5.1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.57, 0.75, 1.7725),  # 1
    (2.781, 1.554, None),
    (16.822, 0.417, 1.5348),
    (1.758, 1.376, None),
    (-6.329, 2.2, 1.6142),  # 5
    (-2.604, 0.816, None),
    (INF, 0.515, None),
    (5.806, 1.126, 1.6201),
    (-2.826, 0.194, None),
    (-3.637, 0.4, 1.6612),  # 10
    (3.229, 0.11, None),
    (2.702, 1.439, 1.5441),
    (-2.707, 0.1, None),
    (INF, 0.4, 1.5168),
    (INF, 2.109, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11360285B2/table-1")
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
