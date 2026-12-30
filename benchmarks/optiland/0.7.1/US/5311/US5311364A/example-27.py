"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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
    1: (-0.034658, -1.54315e-06, 1.62857e-09, -1.51745e-11, -2.42377e-13),
    3: (0.252311, 8.98927e-07, -1.46919e-08, -2.11439e-10, 1.72957e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.604, 6.636, 1.816),  # 1
    (161.304, 3.373, 1.80104),
    (42.738, 0.1, None),
    (16.348, 2.773, 1.847),
    (10.734, 10.097, None),  # 5
    (-9.034, 1.83, 1.847),
    (-11.535, 0.1, None),
    (-78.344, 1.929, 1.78996),
    (78.453, 5.213, 1.8287),
    (-20.449, 27.086, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.024243, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-27")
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
