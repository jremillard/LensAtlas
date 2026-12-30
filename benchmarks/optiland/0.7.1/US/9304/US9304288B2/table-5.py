"""Miniature camera lens, 5 elements, 3.8 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.076166, -0.053568, 0.036654, -0.050448, 0.0, 0.0),
    3: (0.0, 0.041291, -0.11383, 0.0947, -0.047148, 0.0, 0.0),
    4: (0.0, -0.042799, -0.01992, 0.026938, -0.020766, 0.0, 0.0),
    5: (0.0, -0.17022, 0.085667, -0.05566, 0.0043484, 0.0, 0.0),
    6: (0.0, -0.045791, 0.019374, 0.02114, -0.014921, 0.0, 0.0),
    7: (0.0, -0.033414, -0.038239, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.046627, 0.024536, -0.09594, 0.056186, -0.016881, 0.0),
    9: (-3.8174, -0.046764, 0.071232, -0.031929, 0.0080984, -0.00082343, 0.0),
    10: (0.0, -0.096331, 0.032101, -0.0053965, 0.00041544, 0.0, 0.0),
    11: (-5.608, -0.074646, 0.032094, -0.0093263, 0.0016581, -0.00016502, 6.8216e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-60.888, 0.701, 1.531),
    (-1.684, 0.13, None),
    (4.105, 0.416, 1.632),
    (1.568, 0.268, None),  # 5
    (4.134, 0.723, 1.531),
    (9.835, 0.345, None),
    (-4.126, 0.767, 1.531),
    (-0.91, 0.091, None),
    (7.4, 0.596, 1.531),  # 10
    (0.875, 0.379, None),
    (INF, 0.3, 1.517),
    (INF, 0.84, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304288B2/table-5")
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
