"""Telephoto wide-angle lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    10: (0.0, -0.0082567, -2.7542e-05, 1.0247e-06, 1.6905e-06, -2.0236e-07, -5.8172e-09, 1.4768e-09, -6.0362e-11, 7.2505e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.38, 6.33, 1.6516),  # 1
    (48.21, 0.29, None),
    (29.12, 6.06, 1.56384),
    (83.04, 2.52, None),
    (-221.77, 1.9, 1.84666),  # 5
    (44.21, 3.85, None),
    (48.12, 1.45, 1.816),
    (20.07, 8.21, 1.62096),
    (-72.49, 24.04, None),
    (-17.68, 4.17, 1.49171),  # 10
    (-25.82, 28.19719, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4458991A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
