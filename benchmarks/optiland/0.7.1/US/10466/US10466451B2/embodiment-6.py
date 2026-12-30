"""Infrared projection lens, 2 elements, 3.3 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.2107, 0.19454, 0.60335, -3.1879, 11.561, -19.505, 14.016),
    4: (0.88834, 0.12563, 0.089542, -1.0412, 12.755, -41.414, 56.73),
    5: (0.11966, 0.47092, -59.872, 1086.2, -10821.0, 52250.0, -96260.0),
    6: (-0.60821, 0.4212, -3.8951, 18.267, -45.358, 56.576, -27.78),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.05, None),  # 1
    (INF, 0.05, None),
    (0.86, 0.55, 1.6112),
    (1.79, 1.11, None),
    (-0.51, 1.03, 1.6112),  # 5
    (-0.63, 0.56, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10466451B2/embodiment-6")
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
