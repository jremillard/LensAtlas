"""Miniature camera lens, 5 elements, 5.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1446, -0.0045938, -0.053558, 0.17652, -0.3881, 0.45122, -0.24753, -0.011271, 0.074881, -0.025209),
    2: (-17.4473, -0.023869, 0.49728, -1.7095, 3.4016, -4.2077, 3.0566, -1.0615, 0.0082907, 0.068464),
    3: (16.0155, -0.16972, 0.67731, -1.0039, -2.0835, 13.623, -30.477, 36.298, -22.844, 5.9801),
    4: (0.4795, -0.13305, 1.0361, -6.0354, 40.277, -181.2, 516.82, -889.67, 844.44, -337.59),
    6: (-79.2621, 0.27461, -0.59291, 6.2529, -37.856, 138.86, -314.78, 428.92, -319.46, 99.307),
    7: (-3.1779, 0.27994, 0.61832, -7.031, 44.483, -177.12, 442.0, -671.98, 568.66, -205.15),
    8: (13.9771, -0.05618, 0.33246, -0.87679, 1.2183, -1.0021, 0.49823, -0.14501, 0.022493, -0.001418),
    9: (-13.7149, -0.18317, 0.27156, -0.26247, 0.14684, -0.060258, 0.018995, -0.0030299, -4.8063e-05, 4.734e-05),
    10: (-8.3325, -0.14631, -0.71967, 2.1191, -2.5652, 1.7273, -0.69412, 0.16614, -0.021936, 0.0012333),
    11: (-27.0008, -0.03213, -0.51984, 1.0176, -0.94278, 0.51504, -0.17498, 0.036425, -0.0042599, 0.00021451),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3572, 0.8972, 1.55),  # 1
    (-9.5086, 0.06, None),
    (4.6002, 0.24, 1.67),
    (1.5716, 0.2658, None),
    (INF, 0.048, None),  # 5
    (-18.5678, 0.24, 1.55),
    (5.168, 1.3046, None),
    (-6.584, 0.573, 1.65),
    (-4.6292, 0.1264, None),
    (-3.7707, 0.33, 1.54),  # 10
    (-24.3125, 0.2619, None),
    (INF, 0.21, 1.52),
    (INF, 0.3931, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029495B2/table-19")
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
