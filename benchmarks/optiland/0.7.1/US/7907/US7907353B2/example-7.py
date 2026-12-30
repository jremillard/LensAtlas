"""Miniature camera lens, 4 elements, 4.4 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.795, 0.0327, -0.01456, 0.03887, -0.03533),
    2: (0.0, -0.01854, 0.008557, -0.1061, 0.06017),
    4: (0.0, -0.1134, -0.1658, 0.2016, -0.1472),
    5: (0.173, 0.0001133, -0.08589, 0.06315, 0.006474),
    6: (0.0, 0.2258, -0.1718, 0.07945, -0.008773),
    7: (-3.391, -0.02712, 0.01766, -0.00912, 0.002322),
    8: (-2.202, -0.07389, 0.0154, -0.001736, 9.395e-05),
    9: (-6.501, -0.03431, 0.003945, -0.0005062, 2.915e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.58, 0.67, 1.553),  # 1
    (5.075, 0.1, None),
    (INF, 0.64, None),
    (-2.041, 0.42, 1.65),
    (-3.017, 0.3, None),  # 5
    (-1.64, 0.75, 1.523),
    (-1.135, 0.12, None),
    (2.594, 0.68, 1.523),
    (1.276, 1.07, None),
    (INF, 0.15, 1.519),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907353B2/example-7")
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
