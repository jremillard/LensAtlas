"""Zoom lens, 6 elements, 5.902 to 11.498 mm, f/3.53 to 5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d11, d13
    1: (6.2, 3.46, 3.68, 1.16),
    2: (4.05, 8.69, 0.78, 1.23),
    3: (1.0, 8.12, 5.04, 1.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.341, -0.00157613, -0.000157295, 3.25595e-06, 6.64658e-10),
    6: (-1.258, 0.00150474, 7.67463e-05, -8.90504e-06, 8.95276e-07),
    9: (0.0, 0.00348874, 0.000400153, 3.0742e-06, 2.96881e-08),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-413.848, 1.0, 1.8061),  # 1
        (3.317, 1.48, None),
        (7.388, 1.7, 1.84666),
        (43.892, d4, None),
        (INF, -0.2, None),  # 5
        (4.055, 2.19, 1.58313),
        (100.0, 1.13, 1.84666),
        (6.376, 2.43, 1.48749),
        (-15.93, d9, None),
        (44.301, 1.2, 1.48749),  # 10
        (-44.574, d11, None),
        (INF, 1.3, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-7")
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
