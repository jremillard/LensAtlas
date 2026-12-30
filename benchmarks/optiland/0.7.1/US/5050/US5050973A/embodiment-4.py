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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -1.0882e-06, -1.7306e-09, 1.0433e-11, -6.3915e-14, 6.6294e-17, -1.9931e-18, 7.743e-21),
    8: (0.0, 1.0882e-06, 1.7306e-09, -1.0433e-11, 6.3915e-14, -6.6294e-17, 1.9931e-18, -7.743e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.379, 5.0, 1.62135),  # 1
    (59.84, 0.5, None),
    (24.069, 3.21, 1.75),
    (19.44, 7.02, None),
    (INF, 7.02, None),  # 5
    (-19.44, 3.21, 1.75),
    (-24.069, 0.5, None),
    (-59.84, 5.0, 1.62135),
    (-34.379, 284.411, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5050973A/embodiment-4")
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
