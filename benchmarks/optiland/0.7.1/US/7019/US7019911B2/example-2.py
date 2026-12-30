"""Zoom lens, 7 elements, 6.09 to 24.17 mm, f/2.8 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (19.0, 5.65, 3.96, 1.320839),
    2: (6.54, 13.19, 3.62, 1.322605),
    3: (0.78, 28.27, 1.34, 1.326192),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.47397, 0.00139245, -1.76536e-05, 1.93211e-07, 0.0),
    6: (-0.760196, 0.000394992, 8.06311e-06, 1.52192e-07, 2.302745e-09),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (186.908, 1.7, 1.6935),  # 1
        (5.4, 1.98, None),
        (9.188, 2.0, 1.76182),
        (20.411, d4, None),
        (INF, 2.0, None),  # 5
        (5.183, 2.2, 1.8061),
        (23.821, 0.5, 1.69895),
        (4.549, 0.6, None),
        (9.64, 0.5, 1.8061),
        (4.317, 2.6, 1.58313),  # 10
        (-23.713, d11, None),
        (17.314, 1.6, 1.48749),
        (INF, d13, None),
        (INF, 2.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7019911B2/example-2")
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
