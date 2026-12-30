"""Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1037e-07, -6.0344e-10, 2.5438e-11, -1.9565e-13, 9.3704e-16, -2.2208e-18),
    2: (0.0, -1.8057e-07, -8.2853e-11, 8.9313e-12, -5.6667e-14, -1.754e-16, 0.0),
    3: (0.0, 2.2791e-07, -6.4818e-10, -4.8769e-12, 6.8502e-14, 0.0, 0.0),
    4: (0.0, -6.9318e-08, 2.5718e-10, 8.2041e-12, 1.0183e-13, 6.3585e-16, 0.0),
    6: (0.0, 6.9318e-08, -2.5718e-10, -8.2041e-12, -1.0183e-13, -6.3585e-16, 0.0),
    7: (0.0, -2.2791e-07, 6.4818e-10, 4.8769e-12, -6.8502e-14, 0.0, 0.0),
    8: (0.0, 1.8057e-07, 8.2853e-11, -8.9313e-12, 5.6667e-14, 1.754e-16, 0.0),
    9: (0.0, 1.1037e-07, 6.0344e-10, -2.5438e-11, 1.9565e-13, -9.3704e-16, 2.2208e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.451, 4.65, 1.6935),  # 1
    (55.967, 0.15, None),
    (30.302, 2.87, 1.7569),
    (21.162, 8.07, None),
    (INF, 8.07, None),  # 5
    (-21.162, 2.87, 1.7569),
    (-30.302, 0.15, None),
    (-55.967, 4.65, 1.6935),
    (-29.451, 284.13, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5050973A/embodiment-6")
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
