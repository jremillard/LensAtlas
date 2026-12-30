"""Camera lens, 4 elements, 5.53 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.16924, 0.0030054, 0.0029171, -0.0013621, 0.0, 0.0),
    2: (100.0, -0.012464, -0.006245, -0.0086859, 0.0, 0.0),
    4: (3.1085, 0.0087226, -0.0076214, 0.030388, 0.0, 0.0),
    5: (23.273, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (12.6, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.2935, -0.037669, 0.0087035, -0.0011507, 0.00020365, -9.6404e-06),
    8: (0.43253, -0.027834, 0.0057856, -0.00057795, 2.6377e-05, -3.4301e-07),
    9: (-6.7677, -0.022294, 0.0026575, -0.00020245, 9.4731e-06, -1.7258e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.617, 1.2, 1.58913),  # 1
    (11.119, 0.18, None),
    (INF, 0.66, None),
    (-2.219, 0.7, 1.583),
    (-7.883, 0.2, None),  # 5
    (-9.908, 1.59, 1.5318),
    (-1.337, 0.1, None),
    (6.225, 0.88, 1.5318),
    (1.561, 0.8, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),
    (INF, 0.9921203, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-8")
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
