"""Camera lens, 8 elements, 6 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.000407064, -9.23532e-06, -7.96701e-08, -3.61167e-09, -3.615e-11, 2.1958e-14, 8.93836e-15, -1.95337e-15),
    14: (0.0, -0.00035807, 5.60374e-07, -1.61334e-07, 1.41953e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (61.051, 1.2, 1.497),  # 1
    (9.754, 1.33, None),
    (16.3, 1.2, 1.51633),
    (4.933, 9.5, None),
    (18.712, 1.77, 1.816),  # 5
    (-49.78, 6.07, None),
    (INF, 4.08, None),
    (-42.553, 2.22, 1.497),
    (-6.63, 1.0, 1.69895),
    (-16.691, 0.2, None),  # 10
    (12.097, 1.0, 1.72825),
    (9.318, 3.08, 1.497),
    (-26.148, 3.87, None),
    (16.494, 1.5, 1.51633),
    (132.16, 5.71, None),  # 15
    (INF, 1.5, 1.5),
    (INF, 0.6, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369030B2/example-2")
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
