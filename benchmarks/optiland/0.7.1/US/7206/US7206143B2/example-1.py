"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (4.2023, -0.022305, 0.052369, -0.027263, 0.0094663),
    5: (-88.7312, 0.022077, -0.019979, 0.0040561, 0.0),
    6: (268.9032, 0.063212, -0.03677, 0.0085052, 0.0),
    7: (-1.1428, 0.023346, -0.0070393, 0.0026723, 0.00033657),
    8: (-2.3742, -0.028446, -0.0022614, 0.0012522, -8.3678e-05),
    9: (-2.3018, -0.041581, 0.0057947, -0.00068801, 5.1911e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.0587, 0.8585, 1.60311),
    (-10.6981, 0.3951, None),
    (-3.1654, 0.6, 1.57268),
    (5.4377, 0.2033, None),  # 5
    (-27.6495, 1.0398, 1.50913),
    (-2.2615, 0.2, None),
    (1.7649, 0.8, 1.50913),
    (1.5213, 1.5351, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.5182, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-1")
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
