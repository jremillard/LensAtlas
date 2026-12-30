"""Miniature camera lens, 4 elements, 2.918 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0109, -0.005, 0.0904, -0.175, -0.306, -0.132, 5.97, -7.17, 5.0, -0.00689),
    4: (4.09, 0.101, 0.225, 0.00125, 3.27, -3.52, 0.275, -0.88, -48.4, -27.0),
    5: (-370.0, -0.16, -0.0194, -0.0297, -0.0692, -0.0981, 0.0333, 0.363, 0.0, 0.0),
    8: (99.3, -0.0549, -0.0407, -0.00886, 0.00103, 0.00144, -9.4e-05, -0.00115, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.893, 0.361, 1.5305),  # 1
    (INF, 0.302, 1.4997),
    (INF, 0.159, 1.5834),
    (1.459, 0.508, None),
    (9.342, 0.187, 1.5305),  # 5
    (INF, 0.411, 1.4997),
    (INF, 0.441, 1.5305),
    (17.669, 0.809, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-2")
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
