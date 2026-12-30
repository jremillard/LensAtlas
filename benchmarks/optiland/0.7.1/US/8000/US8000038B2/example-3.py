"""Miniature camera lens, 4 elements, 2.895 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.00323, -0.00596, 0.091, -0.0315, -0.397, -0.404, 3.91),
    4: (5.82, 0.104, 0.163, -0.0399, 0.197, 0.273, -0.707),
    5: (-44.1, -0.0696, -0.0297, -0.00984, 0.00486, 0.00738, 0.00252),
    8: (-58.7, -0.0394, -0.00725, -0.0125, 0.00182, -0.000682, 0.000141),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.938, 0.31, 1.5071),  # 1
    (INF, 0.379, 1.48752),
    (INF, 0.1, 1.5737),
    (1.74, 0.734, None),
    (3.356, 0.124, 1.5071),  # 5
    (INF, 0.303, 1.48752),
    (INF, 0.416, 1.5071),
    (4.23, 0.81, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000038B2/example-3")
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
