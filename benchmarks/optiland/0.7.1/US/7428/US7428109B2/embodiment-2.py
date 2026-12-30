"""Miniature camera lens, 2 elements, 1.91 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-19.997305, -0.29352, 0.064064, -17.73, 10.827),
    3: (-2.967407, -1.2639, 1.4651, -1.9914, -1.0016),
    4: (-1.598736, -0.44386, 1.5067, -4.86, 7.483),
    5: (-1.260639, 0.43073, 0.18975, -0.4953, 0.33053),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.13, None),  # 1
    (2.2594, 0.98, 1.53),
    (-0.5232, 0.34, None),
    (-0.3053, 0.53, 1.59),
    (-0.7156, 0.56, None),  # 5
    (INF, 0.21, 1.52),
    (INF, 0.1, None),
    (INF, 0.010556, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7428109B2/embodiment-2")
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
