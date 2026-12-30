"""Reproduction lens, 6 elements, 39.62 mm, f/5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0139997, -8.93844e-06, 9.02373e-08, -3.17409e-09, 2.2644e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.424, 5.07, 1.6968),  # 1
    (27.592, 0.57, None),
    (-31.72, 1.79, 1.76182),
    (158.255, 0.64, None),
    (INF, 1.2, None),  # 5
    (26.171, 6.03, 1.7725),
    (-20.554, 0.54, None),
    (-11.801, 3.47, 1.74077),
    (-12.93, 5.58, None),
    (-11.355, 2.39, 1.62588),  # 10
    (-18.7, 1.17, None),
    (-11.86, 1.82, 1.62588),
    (-19.709, 2.3, None),
    (INF, 0.7, 1.51633),
    (INF, 1.3, None),  # 15
    (INF, 0.7, 1.51633),
    (INF, 19.714557, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606207B2/embodiment-2")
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
