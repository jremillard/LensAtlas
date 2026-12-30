"""Camera lens, 7 elements, 3.28 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000282853, -2.31874e-05, -5.4779e-07, 2.5554e-08),
    6: (0.0, 0.00199625, 8.75142e-05, 1.7348e-05, 0.0),
    12: (0.0, 0.00356447, -4.85901e-05, 4.55959e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.049, 1.2, 1.492),  # 1
    (3.1, 2.56, None),
    (INF, 1.7, 1.492),
    (INF, 1.0, None),
    (-3.666, 2.5, 1.492),  # 5
    (-3.25, 2.1, None),
    (INF, 2.5, None),
    (6.4, 2.4, 1.60311),
    (-6.4, 0.5, None),
    (-5.031, 1.2, 1.583),  # 10
    (4.806, 2.6, 1.492),
    (-4.401, 1.0, None),
    (INF, 1.0, 1.51633),
    (INF, 3.011172, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-13")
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
