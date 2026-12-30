"""Miniature camera lens, 4 elements, 3.89 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.75531, 0.286999, -0.209559, -0.102756, 0.291208, -0.365249, -0.358769, -0.0193176),
    2: (-3.38086, 0.0258237, 0.0276148, -0.770579, 1.85622, -3.55843, 2.8306, -8.29679e-11),
    4: (0.0, 0.282066, -0.182247, 0.644662, -2.8187, 5.95133, -4.36921, -0.000714968),
    5: (-1.26567, 0.320241, -0.0532853, 0.407223, -0.4229, 1.25216, -0.857245, 0.000123973),
    6: (-0.54073, -0.10521, -0.270875, 0.67755, 0.0361915, -0.315268, 0.569963, -2.18216e-05),
    7: (-0.812267, -0.0338847, 0.0530081, -0.32994, 0.739584, -0.303156, -0.0507904, 0.00798698),
    8: (1.0, -0.11614, 0.0344746, 0.00781587, -0.00606219, 0.00120889, -8.33143e-05, 0.0),
    9: (-1.07047, -0.168038, 0.0699714, -0.0257409, 0.00643936, -0.000903767, 5.31794e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2297, 0.475, 1.544),  # 1
    (-11.0527, -0.015, None),
    (INF, 0.07, None),
    (-6.0211, 0.25, 1.634),
    (4.1259, 0.551, None),  # 5
    (-1.05518, 0.466, 1.544),
    (-0.95226, 0.746, None),
    (-50.0, 0.459, 1.535),
    (2.75945, 0.6, None),
    (INF, 0.2, 1.516),  # 10
    (INF, 0.448, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/embodiment-2")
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
