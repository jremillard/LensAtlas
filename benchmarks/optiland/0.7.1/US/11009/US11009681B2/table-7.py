"""Miniature camera lens, 6 elements, 3.939 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.26, -0.000532, -3.67e-05, -6.98e-06, 1.91e-07, 0.0),
    4: (0.16, 0.00875, -0.000792, -6.25e-06, -0.000154, 0.0),
    5: (9.64, 0.00446, -0.000882, -0.000189, -6.74e-05, 0.0),
    6: (-0.11, -0.0031, 0.000695, -0.000544, 0.000113, 0.0),
    8: (1.37, -0.0133, -0.00132, -0.000573, -0.00031, 0.0),
    9: (1.03, -0.0188, 0.0101, -0.00366, 0.000455, 0.0),
    10: (1.9, -0.00436, 0.0128, -0.00501, 0.0009, -2.98e-06),
    11: (99.77, 0.00847, 0.00759, -0.00196, 0.000366, -2.57e-05),
    12: (-103.5, -0.0333, 0.000811, 0.0013, -0.000384, 3.83e-05),
    13: (-7.56, -0.0218, 0.00297, -0.000378, 2.47e-05, -7.93e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.385, 1.898, 1.59),  # 1
    (4.622, 2.466, None),
    (8.388, 4.301, 1.65),
    (2.807, 0.876, None),
    (9.626, 1.599, 1.68),  # 5
    (-5.369, 0.277, None),
    (INF, -0.147, None),
    (3.575, 1.709, 1.54),
    (-3.233, 0.2, None),
    (-3.832, 1.301, 1.66),  # 10
    (-26.918, 0.965, None),
    (8.92, 1.04, 1.54),
    (3.288, 0.991, None),
    (INF, 0.21, 1.52),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009681B2/table-7")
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
