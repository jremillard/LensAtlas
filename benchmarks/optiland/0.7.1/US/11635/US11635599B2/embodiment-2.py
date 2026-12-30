"""Infrared projection lens, 3 elements, 4.21 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.56933, -0.044723, 0.78899, -0.85113, -5.2859, 26.305, -43.439, 26.8),
    4: (-64.109, 0.70392, -1.9684, -0.84112, 37.495, 25.047, -731.62, 1519.7),
    5: (-12.605, -1.6827, -4.5415, 15.233, 132.64, -254.33, -4994.8, 17181.0),
    6: (-0.53884, -8.1457, 41.344, -383.41, 2860.6, -7040.4, -90046.0, 530150.0),
    7: (15.905, -0.45233, 2.2066, -50.738, 428.78, -2006.7, 4492.3, -3414.2),
    8: (-0.11935, -0.44631, 1.5716, -9.2085, 23.237, -20.087, -53.768, 98.85),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.406, None),  # 1
    (INF, -0.406, None),
    (0.827, 0.829, 1.62),
    (1.302, 0.248, None),
    (0.668, 0.263, 1.62),  # 5
    (0.302, 1.003, None),
    (-2.374, 0.482, 1.62),
    (-0.832, 0.503, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11635599B2/embodiment-2")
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
