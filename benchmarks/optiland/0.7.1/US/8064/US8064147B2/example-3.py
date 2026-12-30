"""Miniature camera lens, 6 elements, 2.999 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.82, -0.165, -0.035, -0.4, -0.109, 0.0),
    4: (30.0, -0.0698, -0.00673, -0.0118, 0.268, 0.0),
    5: (-6.19, -0.326, 0.684, 0.406, -1.08, 0.622),
    8: (0.299, -0.0561, 0.473, 0.000618, 0.0222, 0.0831),
    9: (-19.6, -0.269, 0.131, -0.0104, -0.0608, 0.037),
    12: (-6.46, -0.15, 0.0759, -0.0443, 0.013, -0.00157),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.517, 0.165, 1.515),  # 1
    (INF, 0.3, 1.516),
    (INF, 0.089, 1.515),
    (-7.691, 0.411, None),
    (-1.239, 0.05, 1.541),  # 5
    (INF, 0.3, 1.516),
    (INF, 0.2, 1.515),
    (-1.405, 0.375, None),
    (2.059, 0.131, 1.515),
    (INF, 0.5, 1.516),  # 10
    (INF, 0.05, 1.515),
    (1.244, 1.025, None),
    (INF, -0.004923, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8064147B2/example-3")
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
