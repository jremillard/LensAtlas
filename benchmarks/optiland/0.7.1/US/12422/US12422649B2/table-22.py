"""Camera lens, 5 elements, 16.049 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1723, -0.0016573, -2.3491e-05, 5.3021e-07, -4.3832e-09, 6.3671e-11),
    2: (-0.1911, -0.0030158, -3.4045e-05, 1.3726e-06, -1.7734e-08, -3.5995e-10),
    4: (-42.3238, 0.0039503, -0.00037269, 2.3639e-05, -8.1263e-07, 1.1885e-08),
    5: (0.5336, 0.00042256, -1.262e-06, 1.1565e-06, -7.0687e-08, 2.2078e-09),
    9: (13.2218, -0.00046476, -1.4235e-05, 3.6188e-06, -5.1263e-07, 2.7988e-08),
    10: (2.6343, -0.00036322, -5.485e-06, 6.0978e-07, -4.0848e-08, 1.4371e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.0152, 2.0876, 1.63),  # 1
    (5.2402, 2.966, None),
    (INF, 0.4097, None),
    (10.0321, 3.4883, 1.6),
    (-12.8979, 0.1, None),  # 5
    (8.4685, 2.9937, 1.61),
    (-36.4575, 2.6974, 1.88),
    (5.5332, 2.4196, None),
    (-15.2924, 3.2239, 1.7),
    (-9.6869, 1.0, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 2.3764, None),
    (INF, 0.5, 1.52),
    (INF, 0.125, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-22")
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
