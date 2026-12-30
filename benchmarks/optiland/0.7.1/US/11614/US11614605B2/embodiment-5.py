"""Infrared lens with four plastic lenses, 4 elements, 3.38 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.3586, -0.009835, 0.0045309, 0.00036157, -0.00093815, -8.3781e-05, -2.282e-05, -8.293e-06),
    3: (-0.73041, -0.026841, -0.0037106, 0.0042665, -0.0012864, -0.00030563, -8.5068e-05, 4.7049e-05),
    4: (-0.63677, -0.015491, -0.0044793, 0.00099119, -0.00074943, 0.00052669, 8.6538e-07, -1.4715e-05),
    5: (5.6361, 0.0028914, -0.0016346, -0.0075062, 0.002197, -0.0005409, 0.00010836, 2.016e-05),
    6: (-34.898, -0.0073079, 0.02491, -0.035133, 0.019742, -0.0063668, 0.0010425, -6.2771e-05),
    7: (-1.1135, 0.067436, -0.038211, 0.012949, -0.0025665, 0.00067282, -8.2071e-05, 1.8074e-05),
    8: (-4.1483, -0.036355, -0.0058405, 0.0027098, 0.00017208, -0.00023098, 3.7133e-05, -1.5256e-06),
    9: (-4.4648, -0.017713, -0.0083758, 0.0044804, -0.0010759, 0.00013073, -7.8198e-06, 1.1919e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.26, None),  # 1
    (2.232, 0.589, 1.6203),
    (2.792, 0.318, None),
    (2.919, 0.686, 1.6203),
    (5.779, 0.612, None),  # 5
    (-3.858, 0.603, 1.6203),
    (-1.721, 0.031, None),
    (1.944, 0.504, 1.6203),
    (1.41, 1.284, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.1, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11614605B2/embodiment-5")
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
