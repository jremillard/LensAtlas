"""Abbe microscope condenser of two cemented pairs, 11.4 mm, one aspheric surface. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.57  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.556707, 3.35486e-06, -3.29104e-08, 7.0309e-10, -3.49273e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.86, None),  # 1
    (14.375, 12.37, 1.523),
    (-15.792, 3.09, 1.786),
    (-32.96, 0.1, None),
    (8.194, 4.72, 1.589),  # 5
    (INF, 6.18, 1.786),
    (INF, 0.411, None),
    (INF, 1.012, 1.5244),
    (INF, -0.006390938, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4128304A/table-vi")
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
