"""Camera lens, 6 elements, 3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.0011316, -0.00026074, 1.8543e-05),
    2: (0.0, -0.0039941, -0.00052445, 1.4191e-05),
    6: (0.0, -0.016175, -0.00085626, 0.0011676),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.7557, 0.8, 1.5254),  # 1
    (3.2988, 6.0, None),
    (3.1074, 1.0, 1.58144),
    (7.0244, 2.0, None),
    (INF, 1.5189, None),  # 5
    (-66.1397, 0.7, 1.68893),
    (1.8, 1.5, 1.6935),
    (-2.7565, 0.5, None),
    (INF, 0.8, 1.51633),
    (INF, 0.5, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.188818, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775074B2/example-2")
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
