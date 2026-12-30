"""Miniature camera lens, 4 elements, 5.57 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.21832, -0.000248444, -8.09353e-05, -3.51579e-05, 0.0),
    4: (-4.61235, -0.0205741, 0.00822552, -0.000577396, 8.45855e-07),
    5: (-0.95113, 0.0195794, -0.00129789, 0.000606428, -3.48617e-05),
    6: (-3.91138, -0.00055552, -0.00049999, 9.67272e-06, -2.66025e-06),
    7: (-3.84222, -0.002852, 0.000164492, -6.64256e-05, 2.40727e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.67, 2.53, 1.6935),  # 1
    (-3.979, 0.5, 1.84666),
    (-19.768, 0.72, None),
    (-1.791, 1.16, 1.492),
    (-1.847, 0.15, None),  # 5
    (2.085, 1.1, 1.492),
    (1.689, 1.49, None),
    (INF, 0.7, 1.51633),
    (INF, 0.348396, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728047B2/embodiment-2")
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
