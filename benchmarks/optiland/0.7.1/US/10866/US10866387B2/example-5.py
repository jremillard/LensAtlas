"""Camera lens, 5 elements, 5.52 mm, f/1.6. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -0.000915169, -6.14529e-05, 2.02861e-05, -3.34745e-06, 2.61322e-07, -7.73403e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.0, 0.75, 1.51633),  # 1
    (4.477, 0.82, None),
    (6.34, 1.6, 1.95906),
    (18.65, 0.5, None),
    (INF, 0.91, None),  # 5
    (-4.627, 0.81, 1.84666),
    (5.535, 2.64, 1.72),
    (-5.535, 0.15, None),
    (7.033, 2.74, 1.53775),
    (-7.98, 7.755, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.500231, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10866387B2/example-5")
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
