"""Camera lens, 5 elements, 5.15 mm, f/2.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-6591640.0, 0.000631006, 6.5452e-06, 2.02951e-07, -1.9766e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.056, 0.7, 1.7725),  # 1
    (3.607, 4.63, None),
    (7.226, 1.6, 1.7725),
    (-10.376, 1.47, None),
    (INF, 1.92, None),  # 5
    (-3.473, 0.7, 1.84666),
    (13.127, 0.14, None),
    (49.048, 2.1, 1.7725),
    (-4.326, 0.2, None),
    (6.639, 2.5, 1.62299),  # 10
    (-705.127, 2.24, None),
    (INF, 2.5, 1.51633),
    (INF, 0.997264, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940662B2/example-2")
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
