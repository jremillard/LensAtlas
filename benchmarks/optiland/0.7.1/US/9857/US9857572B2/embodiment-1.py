"""Projection lens, 6 elements, 16.735 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.2e-06, -4.12e-08, 1.96e-10, -4.64e-13, 4.57e-16),
    2: (-0.36145, -1.48e-05, -1.55e-07, 3.73e-10, -1.6e-12, -1.62e-15),
    11: (0.0, -3.42e-05, -4.3e-08, -3.38e-10, 1.48e-12, -4.86e-15),
    12: (0.374933, -7.41e-06, -3.11e-08, -1.86e-10, 7.99e-13, -2.14e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (137.2502, 2.67918, 1.525279),  # 1
    (13.20725, 27.03838, None),
    (33.97213, 4.225561, 1.834),
    (-187.736, 10.93017, None),
    (INF, 10.29608, None),  # 5
    (-20.8406, 3.720065, 1.784723),
    (24.97922, 7.16298, 1.618),
    (-58.5681, 0.22863, None),
    (52.27049, 6.060089, 1.772499),
    (-42.2814, 0.670936, None),  # 10
    (-1977.21, 6.877584, 1.525279),
    (-29.4531, 9.91922, None),
    (INF, 25.75, 1.5168),
    (INF, 0.1, None),
    (INF, 0.023972, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9857572B2/embodiment-1")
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
