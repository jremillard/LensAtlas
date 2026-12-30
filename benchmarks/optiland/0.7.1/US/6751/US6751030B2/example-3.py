"""Zoom lens, 10 elements, 7.45 to 37 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d8, d16, d19, d21
    1: (2.0, 30.0, 3.62, 3.04, 2.012249),
    2: (11.42, 10.07, 6.8, 6.02, 2.051744),
    3: (23.2, 1.8, 19.61, 6.39, 2.0007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-2.505, 0.0002312, -1.947e-06, 4.993e-08, -1.152e-09),
    17: (0.8657, -3.579e-05, 1.114e-07, -1.522e-09, 2.917e-10),
}  # fmt: skip


def rows(d2, d8, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (36.174, 5.5, 1.51633),  # 1
        (-2716.614, d2, None),
        (50.435, 1.3, 1.7725),
        (10.608, 4.7, None),
        (198.546, 1.0, 1.7725),  # 5
        (16.816, 1.7, None),
        (15.988, 2.8, 1.84666),
        (37.416, d8, None),
        (INF, 2.3, None),
        (9.853, 2.8, 1.7433),  # 10
        (-422.142, 0.3, None),
        (11.114, 2.4, 1.6968),
        (38.099, 0.7, 1.84666),
        (6.158, 2.0, None),
        (254.815, 1.4, 1.60311),  # 15
        (-146.162, d16, None),
        (16.773, 3.4, 1.73077),
        (-25.584, 0.7, 1.6968),
        (96.538, d19, None),
        (INF, 4.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6751030B2/example-3")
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
