"""Zoom lens, 5 elements, 5.23086 to 16.19444 mm, f/2.4099 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (18.04672, 2.7924, 3.169),
    2: (7.98753, 9.2, 1.86959),
    3: (1.45849, 16.71529, 1.81786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00051669, -7.715e-06, 1.6525e-07, -1.2782e-08),
    6: (0.0, -0.00021967, -1.5855e-05, 7.1172e-07, -4.6968e-08),
    9: (0.0, 0.0017941, 3.4075e-05, 1.1892e-05, -6.1232e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (1148.3249, 1.2, 1.8061),  # 1
        (6.1717, 3.776, None),
        (15.4134, 1.5933, 1.84666),
        (70.9107, d4, None),
        (INF, 0.8, None),  # 5
        (6.0352, 5.2334, 1.72916),
        (-13.5021, 0.1639, None),
        (-69.412, 0.8, 1.84666),
        (6.8167, d9, None),
        (34.9998, 1.5217, 1.72916),  # 10
        (-32.6791, d11, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212242B2/example-2")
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
