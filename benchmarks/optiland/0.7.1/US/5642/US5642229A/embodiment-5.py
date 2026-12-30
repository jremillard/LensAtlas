"""Projection lens for a television tube, 140.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2823.058  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.194873, 6.49213e-08, 3.75849e-12, 5.49921e-15, -2.16561e-18),
    2: (1.952699, 3.14388e-07, 2.48822e-11, 1.03537e-14, -2.56833e-18),
    9: (-50.0, -8.39426e-08, 2.301e-11, -1.70235e-15, -5.88434e-19),
    10: (-50.0, -4.09842e-07, 6.48786e-11, -7.57815e-15, 3.24143e-20),
    11: (-4.128585, -7.25796e-07, -1.85206e-10, -1.55772e-13, 4.60418e-17),
    12: (-28.367727, -8.81716e-08, -5.03473e-10, -4.10296e-14, 2.74453e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (145.016, 12.0, 1.492),  # 1
    (186.897, 29.654, None),
    (-243.808, 4.0, 1.5891),
    (-3107.955, 12.961, None),
    (188.769, 23.565, 1.5891),  # 5
    (-277.965, 16.409, None),
    (221.41, 25.0, 1.5891),
    (-969.535, 6.514, None),
    (406.147, 10.5, 1.492),
    (2875.103, 41.808, None),  # 10
    (117.438, 6.3, 1.492),
    (176.038, 23.779, None),
    (-70.46, 4.0, 1.5168),
    (-83.368, 8.047, None),
    (-80.0, 3.5, 1.62),  # 15
    (INF, 15.0, 1.3997),
    (INF, 7.0, 1.5374),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
