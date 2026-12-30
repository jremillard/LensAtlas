"""Camera lens, 5 elements, 5.03 mm, f/1.6. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -0.000761483, -6.6614e-05, 1.84204e-05, -2.63382e-06, 1.80029e-07, -4.89368e-09),
    10: (0.0, 0.000505841, 8.42039e-06, -8.96945e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-33.941, 0.75, 1.618),  # 1
    (4.196, 1.38, None),
    (7.169, 1.58, 1.95906),
    (31.066, 0.54, None),
    (INF, 0.9, None),  # 5
    (-4.526, 0.8, 1.84666),
    (8.698, 2.37, 1.734),
    (-5.748, 0.15, None),
    (7.219, 2.48, 1.53775),
    (-7.211, 7.755, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.454985, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10866387B2/example-6")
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
