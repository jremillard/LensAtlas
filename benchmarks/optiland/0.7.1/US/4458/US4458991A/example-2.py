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
    10: (0.0, -0.0058796, -0.00011655, 1.4912e-05, 6.2093e-07, -2.1016e-07, -2.1913e-09, 1.5212e-09, -6.9879e-11, 7.0012e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.33, 5.64, 1.6516),  # 1
    (46.6, 0.29, None),
    (28.27, 5.82, 1.51633),
    (92.14, 2.29, None),
    (-175.65, 2.2, 1.84666),  # 5
    (41.88, 3.36, None),
    (65.81, 7.96, 1.63636),
    (-29.57, 1.45, 1.816),
    (-53.41, 22.93, None),
    (-16.58, 4.19, 1.49171),  # 10
    (-24.02, 34.37782, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4458991A/example-2")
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
