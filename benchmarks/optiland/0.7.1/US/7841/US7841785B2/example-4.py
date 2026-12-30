"""Miniature camera lens, 4 elements, 2.979 mm, f/2.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0178, -0.00299, 0.101, -0.00696, -0.367, -0.439, 3.39),
    4: (6.32, 0.117, 0.215, 0.17, 1.01, 0.913, -3.45),
    5: (-45.2, -0.0705, -0.0274, -0.00945, 0.00267, 0.00676, 0.00296),
    8: (-9.45, -0.0351, -0.00732, -0.0125, 0.00177, -0.000639, 0.000211),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.934, 0.362, 1.4875),  # 1
    (INF, 0.427, 1.6886),
    (INF, 0.074, 1.6889),
    (2.194, 0.726, None),
    (4.356, 0.124, 1.5305),  # 5
    (INF, 0.362, 1.6886),
    (INF, 0.619, 1.5305),
    (6.134, 0.753, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-4")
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
