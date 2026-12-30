"""Telephoto lens, 4 elements, 11.78 mm, f/3.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.41194, 0.00085378, 0.00053241, -0.00012997, 3.2907e-05, -4.7294e-06, 0.0, 0.0),
    2: (0.0, -0.0097009, 0.010187, -0.0035919, 0.00039463, 5.2154e-06, 0.0, 0.0),
    4: (25.771, -0.0099792, 0.011148, -0.0042863, 0.00053726, 0.0, 0.0, 0.0),
    5: (-1.3726, 0.0099348, 0.011796, -0.0053868, 0.0038426, -0.0018446, 0.00049829, 0.0),
    6: (0.0, -0.0070163, 0.0031252, 0.002039, -0.00027627, -0.001624, 0.0011132, -0.00018881),
    7: (0.0, -0.019856, 0.012375, -0.014398, 0.011565, -0.0055251, 0.0010021, -3.0639e-05),
    8: (0.0, -0.033768, 0.0037411, -0.0083322, 0.0051671, -0.0018024, -7.0609e-05, 3.8532e-05),
    9: (6.1153, -0.0091693, 0.0015702, -0.00065417, 0.00019566, 0.00012791, -8.8406e-05, 1.7583e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.823, 1.5, 1.54),  # 1
    (20.386, 0.08, None),
    (INF, 0.08, None),
    (11.613, 1.257, 1.66),
    (3.479, 0.754, None),  # 5
    (18.425, 1.5, 1.54),
    (7.043, 0.5, None),
    (-5.784, 1.0, 1.66),
    (-4.956, 0.1, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 4.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12044824B2/example-3")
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
