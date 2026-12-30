"""Wide projector lens 11.65 mm, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.35775e-05, -3.85714e-08, 5.14722e-11, -2.14256e-14),
    2: (0.0, 1.87132e-05, -6.03735e-08, 1.18156e-10, -9.0021e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.466, 4.0, 1.4918),  # 1
    (37.008, 6.82, None),
    (35.56, 2.8, 1.58913),
    (16.235, 9.53, None),
    (456.823, 2.4, 1.58913),  # 5
    (20.24, 8.35, None),
    (26.554, 4.92, 1.8061),
    (-180.497, 6.11, None),
    (60.757, 1.8, 1.58913),
    (12.249, 2.37, None),  # 10
    (16.128, 3.65, 1.69895),
    (48.223, 1.72, None),
    (INF, 2.78, None),
    (-341.014, 7.07, 1.497),
    (-18.761, 1.89, None),  # 15
    (-19.52, 1.9, 1.84666),
    (25.684, 7.67, 1.497),
    (-21.689, 0.25, None),
    (60.515, 6.22, 1.497),
    (-35.791, 0.2, None),  # 20
    (59.234, 4.48, 1.80518),
    (-101.758, 3.5, None),
    (INF, 26.0, 1.5168),
    (INF, 1.0, None),
    (INF, 3.0, 1.48749),  # 25
    (INF, 2.65, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7119966B2/embodiment-2")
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
