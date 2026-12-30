"""Dot projector lens, 3 lenses, 4.15 mm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.6881, 0.25726, 1.678, -16.926, 82.251, -233.88, 358.22, -228.47),
    2: (0.0, 1.1223, 5.724, -98.574, 1564.8, -12401.0, 48386.0, -71410.0),
    3: (-17.6923, 0.92603, -0.83332, -16.711, 43.27, -35.833, 1.5093, 6.8988),
    4: (-3.2087, 1.5415, -2.1816, -9.3646, 143.28, -1779.0, 9638.5, -17981.0),
    6: (-0.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9758, 0.7451, 1.63),  # 1
    (1.7548, 0.5368, None),
    (100.0, 0.28, 1.63),
    (1.0317, 0.9745, None),
    (-2.2004, 0.4935, 1.79),  # 5
    (-1.0686, -0.3, None),
    (INF, 700.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11714266B2/example-5")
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
