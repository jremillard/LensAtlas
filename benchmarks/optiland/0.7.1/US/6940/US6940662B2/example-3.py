"""Camera lens, 5 elements, 5.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1006.82, -0.00080553, 0.000241849, -2.17739e-05, 9.7358e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.064, 0.6, 1.60311),  # 1
    (4.156, 3.9, None),
    (10.475, 1.6, 1.804),
    (-10.553, 1.87, None),
    (INF, 2.16, None),  # 5
    (-3.957, 0.7, 1.84666),
    (27.657, 0.12, None),
    (-736.502, 2.0, 1.7725),
    (-4.385, 0.2, None),
    (7.236, 2.4, 1.58313),  # 10
    (-37.379, 2.89, None),
    (INF, 2.5, 1.51633),
    (INF, 1.037901, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940662B2/example-3")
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
