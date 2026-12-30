"""Miniature camera lens, 6 elements, 1.76 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-23.3, 0.124, -0.0742, 0.032, -0.00817, -0.000113, 0.000434),
    2: (-75.7, 0.198, -0.156, -0.0145, 0.12, -0.099, 0.032),
    3: (2.59, 0.0508, -1.05, 0.696, -1.04, 0.661, -0.512),
    4: (7.13, -0.147, -0.884, 1.2, -7.91, -3.42, -0.851),
    6: (25.8, -0.0246, -0.158, -0.628, 1.38, -0.114, 1.7e-08),
    7: (-24.6, -0.773, -0.204, 0.866, -0.563, -1.7, 1.74),
    8: (56.7, -0.406, -1.72, 4.23, -2.13, -0.661, 0.426),
    9: (0.0, -0.322, -0.153, 0.905, -1.33, 1.11, -0.39),
    10: (-99.0, -0.0435, 0.042, -0.131, 0.0853, -0.0467, 0.0359),
    11: (-0.785, 0.452, -0.485, 0.456, -0.0642, -0.0443, 0.00562),
    12: (-4790.0, -0.212, 0.056, 0.00842, -0.00136, -0.000598, 2.1e-05),
    13: (-5.55, -0.135, 0.0671, -0.0319, 0.00914, -0.00131, 6.55e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.405, 0.453, 1.545),  # 1
    (-2.952, 0.239, None),
    (1.364, 0.27, 1.545),
    (1.545, 0.113, None),
    (INF, 0.095, None),  # 5
    (4.251, 0.526, 1.545),
    (-1.657, 0.062, None),
    (-5.72, 0.2, 1.651),
    (3.25, 0.139, None),
    (86.053, 0.651, 1.545),  # 10
    (-0.714, 0.283, None),
    (4.588, 0.3, 1.535),
    (0.713, 0.257, None),
    (INF, 0.11, 1.517),
    (INF, 0.35, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9817215B2/table-17")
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
