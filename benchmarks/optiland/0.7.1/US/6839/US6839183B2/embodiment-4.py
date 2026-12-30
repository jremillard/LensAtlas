"""Wide zoom lens for a digital camera, 5.46-10.3 mm, f/2.80, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (10.54, 1.97, 3.488, 0.9995043),
    2: (6.07, 5.32, 2.941, 1.000493),
    3: (2.61, 9.08, 2.662, 0.9995832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, -0.00125158, -7.36058e-05, 4.71145e-06, -3.52523e-07, -2.48578e-08, 1.63867e-09, 8.60799e-11, -6.99256e-12),
    6: (0.0, -0.000271931, -4.28856e-06, 1.39331e-07, -1.82447e-08, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.000527088, 5.38798e-05, -4.49466e-06, 3.84591e-07, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.000237561, 1.80259e-05, -1.22704e-06, 4.26973e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (131.264, 1.19, 1.8061),  # 1
        (4.339, 1.79, None),
        (10.025, 1.71, 1.84666),
        (83.514, d4, None),
        (INF, 1.0, None),  # 5
        (5.254, 2.89, 1.72342),
        (-12.832, 0.21, None),
        (-10.581, 0.8, 1.80518),
        (4.956, 0.39, None),
        (7.243, 2.6, 1.5168),  # 10
        (-10.538, d11, None),
        (8.736, 1.65, 1.48749),
        (20.34, d13, None),
        (INF, 3.25, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6839183B2/embodiment-4")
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
