"""Zoom lens, 5 elements, 23.2 to 65.8 mm, f/5.65 to 9.68. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d11
    1: (1.3, 6.11, 9.092783),
    2: (5.28, 2.73, 24.093446),
    3: (7.5, 1.16, 39.047981),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.000610573, -1.62954e-05, 9.31807e-07, -1.93524e-07, 5.70399e-09),
    9: (0.0, 0.000185627, -1.3566e-05, -4.6436e-07, 1.25505e-08, -7.65374e-10),
    10: (0.4022, 0.000305796, -1.603e-05, 7.67961e-07, -2.06933e-08, 2.98322e-10),
    11: (0.0, -0.000335945, 2.68683e-06, -8.29663e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-24.487, 0.9, 1.789039),  # 1
        (-64.858, 0.1, None),
        (13.264, 2.19, 1.54937),
        (-67.322, d4, None),
        (INF, 0.3, None),  # 5
        (-11.233, 2.35, 1.48749),
        (-22.177, 1.7, None),
        (109.718, 3.35, 1.48749),
        (-6.982, d9, None),
        (-8.35, 1.0, 1.490959),  # 10
        (20.059, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
