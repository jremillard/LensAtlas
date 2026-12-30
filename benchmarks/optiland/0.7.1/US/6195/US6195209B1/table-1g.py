"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1G. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 990.544  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.8386e-07, 7.8317e-09, -7.4925e-11, 6.3331e-14, 1.4726e-16, -4.7105e-20),
    2: (-0.87623, 2.4794e-05, -3.654e-08, 1.4596e-09, -8.1096e-12, -1.4567e-14, 1.3092e-16),
    13: (0.0, 1.3549e-05, 2.1636e-08, -1.4773e-10, 6.7442e-13, -1.4352e-15, 1.7667e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.6089, 3.32, 1.5333),  # 1
    (11.2724, 17.48853, None),
    (-98.8496, 1.66, 1.713),
    (45.3051, 5.395, 1.69894),
    (-37.286, 15.89351, None),  # 5
    (INF, 16.80939, None),
    (INF, 7.885, 1.48749),
    (-17.4743, 1.66, 1.80518),
    (-46.051, 0.415, None),
    (70.217, 8.3, 1.58913),  # 10
    (-31.467, 0.415, None),
    (-366.8816, 4.98, 1.5333),
    (-49.4824, 5.54915, None),
    (INF, 30.0, 1.5168),
    (INF, 2.75, 1.45846),  # 15
    (INF, 5.01802, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-1g")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
