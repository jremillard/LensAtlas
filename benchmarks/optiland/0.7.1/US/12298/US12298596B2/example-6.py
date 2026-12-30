"""Projection lens, 6 elements, 16.519 mm, f/1.440. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 4.00667e-05, -5.13982e-07, 3.32289e-09, -4.53054e-12, -7.66198e-14, 4.46135e-16, -7.4657e-19),
    3: (-0.607331, 4.69705e-05, -4.51513e-07, -6.76089e-09, 2.07723e-10, -2.15824e-12, 9.84137e-15, -1.57352e-17),
    13: (0.0, -2.08627e-05, 7.53415e-08, -2.00515e-09, 1.56133e-11, -1.09577e-13, 4.80053e-16, -9.38973e-19),
    14: (0.0, -7.93368e-06, 1.26599e-07, -2.67486e-09, 1.88509e-11, -9.24268e-14, 2.90255e-16, -4.56563e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (175.13, 3.5, 1.5251),
    (11.55, 16.91831, None),
    (INF, 12.536, None),
    (37.17, 6.022, 1.8503),  # 5
    (-106.01, 6.02532, None),
    (INF, 3.528, None),
    (54.85, 10.211, 1.4875),
    (-19.14, 2.0, 1.8467),
    (35.79, 5.649, None),  # 10
    (43.61, 7.782, 1.5163),
    (-27.61, 0.1, None),
    (55.06, 5.78, 1.5251),
    (-60.09, 5.0, None),
    (INF, 0.00019, None),  # 15
    (INF, 24.5, 1.5168),
    (INF, 5.84218, None),
    (INF, -0.023, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298596B2/example-6")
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
