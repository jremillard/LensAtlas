"""Reproduction lens, 3 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.703889, -1.017756e-06, 3.696271e-10, -7.811181e-12),
    2: (-10.7285309, 1.547195e-05, 2.107858e-09, 2.2813e-13),
    3: (1.1766105, -1.188108e-05, 3.23403e-10, 2.771647e-13),
    4: (-0.3149027, -2.017066e-06, 8.566413e-10, 5.543184e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.63, 20.41, 1.4923),  # 1
    (62.76, 2.63, None),
    (-29.42, 3.62, 1.5883),
    (79.29, 0.36, None),
    (INF, 6.66, None),  # 5
    (181.55, 12.93, 1.7162),
    (-44.67, 82.7485, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6259570B1/example-3")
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
