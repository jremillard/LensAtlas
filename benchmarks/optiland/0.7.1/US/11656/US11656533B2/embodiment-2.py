"""Telephoto lens, 3 elements, 23.4 mm, f/4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0001736, 8.428e-06, -1.411e-06, 0.0),
    3: (0.0, 0.003285, -6.316e-05, 3.193e-06, 0.0),
    4: (0.0, 0.0001806, 0.0001274, -2.031e-06, 0.0),
    5: (0.0, -0.0003758, 0.0001392, -3.854e-06, 0.0),
    6: (0.0, -0.006854, 0.001167, -9.539e-05, 3.052e-06),
    7: (0.0, -0.01237, 0.001175, -7.002e-05, -8.449e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.694, None),  # 1
    (5.343, 2.372, 1.544),
    (-5.184, 0.059, None),
    (-5.764, 1.361, 1.65),
    (-8.227, 0.048, None),  # 5
    (47.217, 0.851, 1.544),
    (2.924, 13.119, None),
    (INF, 0.3, 1.517),
    (INF, 2.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11656533B2/embodiment-2")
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
