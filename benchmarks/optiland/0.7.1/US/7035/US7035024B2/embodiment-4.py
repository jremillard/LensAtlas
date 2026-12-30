"""Camera lens, 3 elements, 3.8 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.914977, 0.067813, -0.10197, 0.091784, -0.028052),
    5: (-3.289778, -0.010446, 0.012025, -0.0032957, 0.0031987),
    6: (-1.0, -0.066725, -0.00013403, -0.00081653, -0.0010059),
    7: (-1.943849, -0.040313, -0.00025911, -0.0011559, 0.00015674),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (2.0, 1.0, 1.50914),
    (-7.09, 0.44, None),
    (-0.992, 0.97, 1.50914),
    (-1.704, 0.1, None),  # 5
    (1.982, 1.04, 1.50914),
    (2.536, 0.56, None),
    (INF, 0.45, 1.51633),
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 0.5157792, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035024B2/embodiment-4")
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
