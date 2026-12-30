"""Wide-angle lens, 6 elements, 1.32 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.9304, 0.00050202, -1.0419e-05, 1.1305e-07, -7.59e-10, 3.1527e-12, -7.417e-15, 7.6136e-18),
    2: (0.0, 0.0014333, 1.4273e-05, -1.8068e-06, 6.3509e-08, -1.2163e-09, 1.3419e-11, -6.4867e-14),
    3: (-1.1834, -0.002732, 8.9588e-05, -6.3144e-06, 2.0457e-07, -2.9061e-09, 1.5658e-11, 0.0),
    4: (-1.0383, 0.038555, -0.012016, 0.0092398, -0.0028599, 0.00034535, -1.4886e-05, 1.6962e-07),
    5: (-0.8164, 0.0084349, 0.0011506, -0.00051212, 0.00012024, -1.2161e-05, -1.3436e-06, 0.0),
    6: (89.999, 0.012739, -0.0035421, 0.00097646, -0.00057451, 0.00018288, -2.8773e-05, 1.9623e-06),
    8: (-5.8119, 0.0084494, -0.0058183, -0.10234, 0.24617, -0.46361, 0.28752, 0.0),
    9: (-5.5576, -0.12189, -0.11773, 0.19474, -0.27826, 0.21327, -0.056061, 0.0),
    10: (-7.5938, -0.1984, 0.12784, -0.12323, -0.0018879, 0.15087, -0.069058, 0.0),
    11: (0.0, -0.1043, 0.15515, -0.14775, 0.09673, -0.032914, 0.0047323, 0.0),
    12: (-10.32, 0.010463, -0.0045253, 0.0015909, -0.00062303, 0.00012091, -7.417e-06, 0.0),
    13: (-0.57428, 0.053833, -0.0082898, 0.0023777, -0.00060349, 6.2784e-05, -1.5117e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.01, 3.319, 1.515),  # 1
    (264.705, 2.993, None),
    (3.027, 2.5, 1.544),
    (0.687, 4.027, None),
    (4.655, 2.32, 1.633),  # 5
    (-21.012, 1.09, None),
    (INF, 0.015, None),
    (3.695, 0.97, 1.515),
    (-1.56, 0.05, None),
    (-1.625, 0.4, 1.65),  # 10
    (INF, 0.354, None),
    (2.133, 2.5, 1.515),
    (-1.905, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.409, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10042143B2/example-6")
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
