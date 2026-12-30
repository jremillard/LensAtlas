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
    1: (-0.002573, -1.79411e-07, 9.10678e-10, 1.87968e-12, -2.99375e-14),
    8: (0.715988, -1.51707e-07, 2.3578e-09, 8.16645e-12, -3.74693e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.072, 7.038, 1.816),  # 1
    (113.114, 2.149, 1.8436),
    (34.689, 0.357, None),
    (13.319, 2.312, 1.847),
    (9.882, 10.209, None),  # 5
    (-8.578, 1.877, 1.847),
    (-10.906, 0.38, None),
    (-85.013, 2.148, 1.84153),
    (141.065, 5.515, 1.81673),
    (-20.498, 27.567, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.139449, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-42")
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
