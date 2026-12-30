"""Miniature camera lens, 3 elements, 4.69 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-21.3441, 0.0, -0.15404, 0.0, 0.012225, 0.0, 0.0015458, 0.0, 0.00057028),
    4: (-5.2433, 0.0, -0.12549, 0.0, 0.0084205, 0.0, -0.00069704, 0.0, -8.6342e-05),
    5: (-1.3226, 0.037477, -0.074257, -0.010112, -0.011407, 0.0096054, -0.00048564, 0.00271525, -0.001307),
    6: (-0.8845, 0.024171, -0.17325, 0.072439, -0.0010093, -0.013495, 0.0059329, -0.00078251, -3.2726e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8987, 1.6, 1.713),  # 1
    (14.3176, 0.9, None),
    (-2.3376, 1.3, 1.50869),
    (-1.3881, 0.1, None),
    (2.9505, 0.8, 1.50869),  # 5
    (1.6148, 1.78, None),
    (INF, 0.8, 1.5168),
    (INF, -0.002254, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7180687B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
