"""Miniature camera lens, 2 elements, 1.93 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.097  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-27.9387, 0.025715, -0.093289, 0.00016142, 9.2758e-05),
    3: (-1.9142, -0.24149, -0.0040915, -4.3428e-05, -3.7265e-07),
    4: (-1.6239, 0.098149, 0.0016608, 1.8262e-05, 1.6129e-07),
    5: (-1.5803, 0.2149, 0.0088441, 0.0013388, 5.0377e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3446, None),  # 1
    (2.086, 1.4277, 1.531029),
    (-0.6, 0.3565, None),
    (-0.3489, 0.7996, 1.583599),
    (-0.6158, 0.0, None),  # 5
    (INF, 0.55, 1.51678),
    (INF, 0.2803, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6650485B2/embodiment-5")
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
