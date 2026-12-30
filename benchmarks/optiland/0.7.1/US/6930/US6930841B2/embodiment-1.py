"""Miniature camera lens, 3 elements, 3.93 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-6.4807, 0.0, -0.28445, 0.0, 0.11775, 0.0, 0.0075968, 0.0, 0.0058657),
    4: (-2.7374, 0.0, -0.18745, 0.0, 0.10618, 0.0, -0.062715, 0.0, 0.017418),
    5: (-9.4898, 0.0037926, 0.028421, -0.028333, -0.001232, 0.011369, 0.0001, -0.0031926, 0.00076681),
    6: (-1.9217, 0.043276, -0.13535, 0.026563, 0.037721, -0.014707, -0.0072, 0.0058518, -0.001087),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.9263, 1.3, 1.48749),  # 1
    (27.7528, 0.95, None),
    (-1.3101, 0.9, 1.50869),
    (-1.3128, 0.1, None),
    (1.928, 0.85, 1.50869),  # 5
    (2.198, 1.71, None),
    (INF, 0.7, 1.5168),
    (INF, -0.004158, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6930841B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
