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
    1: (-0.00775, -4.52796e-07, 1.75905e-09, -2.80057e-13, -1.0458e-13),
    3: (0.097573, 3.56217e-07, -1.84123e-09, -3.03233e-11, -2.95016e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.11, 7.246, 1.816),  # 1
    (102.481, 2.452, 1.84666),
    (35.71, 0.282, None),
    (13.941, 2.343, 1.84666),
    (10.117, 10.292, None),  # 5
    (-8.472, 1.915, 1.84666),
    (-10.766, 0.313, None),
    (-87.472, 2.123, 1.84666),
    (156.214, 5.485, 1.816),
    (-20.433, 27.252, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.030021, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-25")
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
