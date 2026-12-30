"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (17.3876, -0.13148, 0.18184, -0.75355, 0.56174),
    3: (-3.7592, -0.12454, 0.003701, 0.00082207, -0.0059303),
    4: (0.0, 0.048721, -0.068012, 0.039588, -0.0044794),
    5: (-7.7969, 0.0039472, 0.045689, -0.043324, 0.015076),
    6: (0.0, -0.12224, 0.10558, -0.039962, 0.0020606),
    7: (-72.0657, -0.035925, 0.018804, -0.00048241, -0.0019351),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-28.9244, 1.4906, 1.717),
    (-0.8215, 0.1, None),
    (-7.1595, 0.6, 1.84666),
    (0.9897, 0.4137, None),  # 5
    (3.7363, 0.8851, 1.52542),
    (-5.0481, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.401, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-3-lens-table-13")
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
