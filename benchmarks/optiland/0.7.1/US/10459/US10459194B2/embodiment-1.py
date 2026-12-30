"""Infrared projection lens, 4 elements, 4.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.84403, -0.010677, -0.018032, -0.076615, 0.013092, 0.0, 0.0),
    4: (-326.22, 0.02601, -0.014891, 0.019209, -0.015576, 0.0, 0.0),
    5: (16.912, 0.047586, 0.094453, 0.060812, 0.011717, 0.0022304, -0.1302),
    6: (-73.427, -0.04711, -0.092715, 0.059737, 0.034487, -0.040669, -0.061812),
    7: (19.126, -0.67094, 2.2042, 1.102, -46.783, 356.77, -144.3),
    8: (-3.0145, 1.5973, 8.3575, -84.614, 224.72, 4597.0, -27594.0),
    9: (55.651, 0.079115, -1.0659, 4.2545, -4.5758, 2.2936, 1.6728),
    10: (-0.86108, -0.32845, 0.56358, -2.1332, 2.8358, 0.77635, -1.7925),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.226, None),  # 1
    (INF, -0.226, None),
    (1.314, 0.598, 1.6809),
    (-97.791, 0.036, None),
    (4.263, 0.327, 1.6112),  # 5
    (4.808, 0.608, None),
    (-2.03, 0.25, 1.6112),
    (0.568, 0.779, None),
    (-5.179, 0.513, 1.6112),
    (-0.917, 0.398, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10459194B2/embodiment-1")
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
