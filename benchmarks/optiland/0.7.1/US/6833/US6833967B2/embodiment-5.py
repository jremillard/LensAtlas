"""Camera lens, 6 elements, 5 mm, f/3.9. Optiland 0.7.1.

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
    6: (-0.248049, -0.00393346, -0.000886621, 0.000394119, 4.89602e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.166, 0.6, 1.51633),  # 1
    (2.623, 3.61, None),
    (5.638, 1.59, 1.6968),
    (-7.009, 1.35, None),
    (INF, 1.77, None),  # 5
    (-2.852, 0.6, 1.84666),
    (11.229, 0.13, None),
    (30.862, 2.2, 1.804),
    (-4.193, 0.2, None),
    (10.534, 2.2, 1.7725),  # 10
    (-18.389, 1.88, None),
    (INF, 2.2, 1.51633),
    (INF, 1.001706, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833967B2/embodiment-5")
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
