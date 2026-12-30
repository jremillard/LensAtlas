"""Camera lens, 6 elements, 5.501 mm, f/3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-8.20862, -0.00458124, 0.000516377, -5.40431e-05, 3.94434e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.628, 0.6, 1.51633),  # 1
    (2.655, 3.71, None),
    (4.907, 1.77, 1.58313),
    (-5.304, 1.5, None),
    (INF, 1.73, None),  # 5
    (-3.304, 0.6, 1.84666),
    (9.127, 0.24, None),
    (96.618, 2.2, 1.804),
    (-4.948, 0.2, None),
    (11.761, 2.2, 1.7725),  # 10
    (-13.971, 2.27, None),
    (INF, 2.2, 1.51633),
    (INF, 1.006418, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833967B2/embodiment-3")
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
