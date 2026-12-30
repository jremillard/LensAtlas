"""Two-lens aspheric bar code reader lens, 18 mm, f/6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1366, -0.00023607, 3.3315e-06, -5.6133e-06, -3.3887e-08),
    2: (2.4166, -0.0033291, -0.0012824, 0.00017505, -0.00027484),
    4: (2.4166, 0.0033291, 0.0012824, -0.00017505, 0.00027484),
    5: (0.1366, 0.00023607, -3.3315e-06, 5.6133e-06, 3.3887e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.1974, 3.0, 1.49),  # 1
    (3.0902, 1.25, None),
    (INF, 1.25, None),
    (-3.0902, 3.0, 1.49),
    (-3.1974, 23.459, None),  # 5
    (INF, 0.8, 1.505),
    (INF, 0.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166830A/example-2")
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
out["f1"] = focal_length(lens)
print(json.dumps(out))
