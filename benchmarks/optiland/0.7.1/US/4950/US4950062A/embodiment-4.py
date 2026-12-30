"""Projection lens, 5 elements, 127.3 mm, f/1.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-13.5632, -7.51572e-11, -3.1396e-11, 3.85386e-15, -5.6577e-19),
    2: (-0.000716866, -7.77068e-08, -6.65768e-12, -6.77187e-16, -7.56652e-21),
    7: (-1.57644, 4.87928e-07, -2.90144e-11, 6.71503e-14, -6.2303e-18),
    8: (-132.102, 5.025e-07, -3.73564e-11, 1.10709e-13, -1.76059e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (233.83, 11.32, 1.493834),  # 1
    (-9416.98, 84.61, None),
    (94.529, 35.46, 1.518253),
    (-147.706, 0.94, None),
    (-144.721, 4.72, 1.624084),  # 5
    (-662.684, 15.49, None),
    (369.001, 11.32, 1.493834),
    (-356.409, 56.11, None),
    (-55.784, 4.72, 1.518253),
    (INF, 8.9, 1.4),  # 10
    (INF, 10.4, 1.54),
    (INF, -14.34552, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4950062A/embodiment-4")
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
