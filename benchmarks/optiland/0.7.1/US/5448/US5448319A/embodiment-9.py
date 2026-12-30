"""Camera lens, 3 elements, 7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00057683, 1.3353e-05, 6.1032e-07),
    8: (0.0, -0.0007601, -0.00019291, -5.1452e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.6583, 1.1242, 1.48749),  # 1
    (3.341, 3.3199, None),
    (INF, 6.8, 1.51633),
    (INF, 1.0, None),
    (INF, 0.6968, None),  # 5
    (6.1028, 2.6923, 1.80518),
    (2.2505, 2.4463, 1.60342),
    (-6.721, 5.5492, None),
    (INF, 4.53, 1.54771),
    (INF, 0.8, 1.5242),  # 10
    (INF, 1.00013, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-9")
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
