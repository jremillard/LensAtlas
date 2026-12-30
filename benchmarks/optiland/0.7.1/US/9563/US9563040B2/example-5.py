"""Endoscope objective, 7 elements, 0.547 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.028  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.172083, -0.21606, 0.0971054, 0.0),
    6: (-5.101829, 0.0770935, -0.0124607, -0.00617295, 0.00185243),
    18: (0.0, 0.159629, -0.124019, 0.142429, -0.0489314),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.294118, 1.883),  # 1
    (0.8479, 0.487395, None),
    (INF, 0.464607, 1.9343),
    (-3.36303, 0.084034, None),
    (-8.40336, 0.840336, 1.5163),  # 5
    (1.22079, 0.533938, None),
    (INF, 0.504202, 1.5163),
    (INF, 0.02521, None),
    (INF, 0.281827, None),
    (5.09426, 0.94958, 1.792),  # 10
    (-5.09426, 0.130195, None),
    (2.79328, 1.310924, 1.7292),
    (-2.79328, 0.327731, 1.9343),
    (INF, 0.084034, None),
    (INF, 0.336134, 1.5163),  # 15
    (INF, 0.084034, None),
    (2.89916, 1.159664, 1.5163),
    (-2.43697, 0.554439, None),
    (INF, 0.756303, 1.5163),
    (INF, 0.588235, 1.5163),  # 20
    (INF, 0.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9563040B2/example-5")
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
