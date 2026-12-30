"""Miniature camera lens, 5 elements, 3.851 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.4062, 0.54948, -0.98772, 1.9411, -2.2266, -0.26033, 5.0776, -7.3263, 4.62, -1.1488),
    2: (-38.374, -0.12985, 0.3816, -1.1107, 2.0516, -1.5401, -0.16824, -0.48439, 2.276, -1.3739),
    3: (-422.29, -0.084786, 0.19268, 0.52537, -1.237, -4.8119, 28.137, -55.947, 51.668, -18.581),
    4: (1.1669, 0.060005, -0.31043, 3.6296, -9.1263, -14.458, 153.3, -404.03, 487.94, -230.56),
    5: (252.21, -0.26798, -0.079768, 3.3155, -21.842, 59.381, -47.042, -104.68, 245.63, -146.76),
    6: (-509.62, -0.1276, -0.25631, 1.2933, -4.326, 5.9198, 0.0014677, -9.7817, 10.909, -3.8179),
    7: (65.754, -0.40209, 0.73864, -0.78048, -0.76512, 2.7553, -2.7069, 0.30174, 1.2852, -0.62319),
    8: (-69.0, -0.51848, 0.93481, -1.2344, 1.1037, -0.4417, -0.074175, 0.11931, -0.029831, 0.0011258),
    9: (-30.45, -0.27684, 0.15675, -0.043113, 0.0060007, -5.5872e-05, -0.00013744, 2.5455e-05, -2.0767e-06, 6.5573e-08),
    10: (-8.4498, -0.11394, 0.044911, -0.013163, 0.0020917, -7.1745e-05, -3.0548e-05, 2.9186e-06, 3.4987e-07, -4.3254e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.229, 0.665, 1.544),  # 1
    (4.966, 0.058, None),
    (12.303, 0.23, 1.661),
    (3.641, 0.288, None),
    (38.167, 0.253, 1.661),  # 5
    (6.334, 0.172, None),
    (-10.151, 0.276, 1.636),
    (-3.639, 0.605, None),
    (3.32, 0.732, 1.535),
    (1.675, 0.4747, None),  # 10
    (INF, 0.21, None),
    (INF, 0.32, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10816758B2/table-2")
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
