"""Zoom lens, 5 elements, 39.3 to 86.9 mm, f/3.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (16.9245, 6.718712),
    2: (8.5875, 25.201132),
    3: (2.9994, 52.64481),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.2288, 2.5309e-05, 3.2346e-07, -2.2486e-09, 2.9186e-11),
    8: (0.0, 1.968e-05, 3.9318e-07, -3.1302e-09, 0.0),
    9: (-0.003, -1.7618e-05, 3.1893e-07, -5.4907e-09, 1.2852e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (32.5411, 2.0, 1.49216),  # 1
        (28.4602, 6.028, None),
        (32.3365, 1.6, 1.69895),
        (17.8136, 1.723, None),
        (25.8956, 7.277, 1.4645),  # 5
        (-14.7867, 1.0, None),
        (INF, d7, None),
        (-45.0078, 2.999, 1.49216),
        (-28.5755, 6.343, None),
        (-11.9582, 1.0, 1.51728),  # 10
        (-151.5315, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386321A/example-7")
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
