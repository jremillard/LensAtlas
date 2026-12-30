"""Miniature camera lens, 3 elements, 2.14 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.27501, -0.26574, 3.8086, -18.294, 15.695, -0.03125, 0.0, 0.0),
    3: (3.0, -0.13898, -1.3642, 20.832, -146.17, 6.4544e-07, 0.0, 0.0),
    4: (-19.468, -0.0018865, 1.0293, -28.485, 341.03, -1534.4, 0.0, 0.0),
    5: (-1.0, 0.36947, 2.3228, 4.6371, -11.036, 12.727, 0.0, 0.0),
    6: (-1.0, -0.99412, 0.23263, 2.5712, -8.0468, -64.098, 61.239, 431.97),
    7: (-6.4419, -0.25102, 0.071398, -0.13453, 0.089886, -0.034187, -0.030221, 0.019014),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.097, None),  # 1
    (0.717, 0.357, 1.544),
    (-47.081, 0.112, None),
    (-2.04, 0.269, 1.65),
    (24.027, 0.236, None),  # 5
    (-28.927, 0.893, 1.544),
    (3.281, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.21, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-1")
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
