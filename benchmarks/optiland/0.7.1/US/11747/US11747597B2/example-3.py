"""Miniature camera lens, 6 elements, 4.11 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.334, 0.004, 0.015, 0.001, -0.129, 0.276, -0.26, 0.08, 0.0),
    2: (0.979, -0.045, -0.164, 0.64, -1.34, 1.515, -0.869, 0.197, 0.0),
    3: (-0.947, -0.007, -0.083, 0.558, -1.162, 1.24, -0.565, 0.079, 0.0),
    4: (1.0, 0.023, 0.082, -0.117, 0.255, -0.292, 0.078, 0.181, 0.0),
    5: (-1.0, -0.096, 0.281, -1.902, 5.899, -10.097, 8.803, -2.899, 0.0),
    6: (0.0, -0.052, -0.103, 0.455, -1.604, 2.896, -2.703, 1.086, 0.0),
    7: (0.953, -0.109, -0.18, 0.49, -0.261, -1.271, 2.562, -1.948, 0.546),
    8: (13.443, -0.088, -0.274, 0.749, -0.997, 0.715, -0.258, 0.036, 0.0),
    9: (2.121, 0.084, -0.382, 0.478, -0.38, 0.159, -0.032, 0.002, 0.0),
    10: (-14.908, -0.092, 0.015, 0.019, -0.022, 0.009, -0.002, 0.0, 0.0),
    11: (-2.897, -0.424, 0.248, -0.077, 0.01, -0.002, 0.0, 0.0, 0.0),
    12: (-1.007, -0.328, 0.185, -0.08, 0.02, -0.005, 0.001, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4467, 0.6342, 1.545),  # 1
    (6.2504, 0.052, None),
    (31.5159, 0.23, 1.667),
    (5.5384, 0.2113, None),
    (6.2696, 0.2975, 1.546),  # 5
    (10.9247, 0.3253, None),
    (-146.5455, 0.26, 1.667),
    (15.3654, 0.3375, None),
    (11.4177, 0.5972, 1.656),
    (5.3366, 0.1, None),  # 10
    (1.5986, 0.59, 1.536),
    (1.4332, 0.198, None),
    (INF, 0.11, 1.518),
    (INF, 0.7107, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11747597B2/example-3")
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
