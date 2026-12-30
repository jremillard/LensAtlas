"""Zoom lens, 6 elements, 24.84 to 77.3 mm, f/4.2 to 11.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d13
    1: (1.0, 8.05, 6.469633),
    2: (5.3, 3.72, 21.500046),
    3: (10.15, 1.0, 46.113313),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.9143, -0.00022273, -1.4559e-05, 1.0733e-06, -4.1774e-08),
    7: (-0.4349, -2.3e-06, -1.4931e-06, 6.9312e-08, -7.555e-10),
    10: (0.0, 1.2492e-06, -1.476e-06, 3.0688e-08, -5.6794e-11),
    11: (0.0, -9.2618e-05, -9.3913e-07, 6.1653e-09, 1.1771e-10),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-19.288, 1.0, 1.84666),  # 1
        (-50.803, 0.15, None),
        (33.453, 2.92, 1.54814),
        (-24.017, d4, None),
        (INF, 2.77, None),  # 5
        (-12.351, 3.93, 1.52542),
        (-11.388, 0.15, None),
        (-23.141, 3.71, 1.53996),
        (-9.103, d9, None),
        (-152.371, 2.3, 1.52542),  # 10
        (-105.603, 3.52, None),
        (-12.239, 1.5, 1.8061),
        (396.97, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940657B2/embodiment-5")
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
