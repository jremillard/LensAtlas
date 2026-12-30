"""Miniature camera lens, 5 elements, 1.89 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-38.915, 0.13206, -0.034944, -0.010865, 0.017466, -0.0065956, 0.00077302, 0.0),
    3: (21.855, 0.46416, -0.53429, 1.4047, -2.63, 2.9214, -1.2602, 0.0),
    5: (10.867, -0.011409, -0.91234, 10.229, -76.253, 312.69, -681.27, 612.57),
    6: (-1.2031, 0.33592, -2.1561, 8.5154, -22.613, 35.169, -29.921, 10.595),
    7: (-22.226, 0.012319, -1.1774, 4.8799, -11.403, 15.062, -10.74, 3.1646),
    8: (-1.9702, -0.31249, 0.42522, -0.42666, 0.26553, -0.10064, 0.020741, -0.0019744),
    9: (2.3038, 0.22949, -0.27552, 0.28656, -0.14468, 0.028307, 0.0026683, -0.0013892),
    10: (-1.2894, 0.095956, 0.05425, -0.25737, 0.30207, -0.15162, 0.035178, -0.0031223),
    11: (-7.6906, -0.17066, 0.010584, 0.023344, -0.013031, 0.0038723, -0.00059849, 3.656e-05),
    12: (-3.5444, -0.18094, 0.09868, -0.037097, 0.0087051, -0.0012179, 8.9474e-05, -2.4637e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-2.75, 0.451, 1.54),
    (-30.842, 0.667, None),
    (INF, 0.004, None),
    (4.216, 0.965, 1.54),  # 5
    (-0.954, 0.03, None),
    (3.871, 0.291, 1.66),
    (1.335, 0.457, None),
    (-2.77, 0.807, 1.54),
    (-0.952, 0.14, None),  # 10
    (1.145, 0.353, 1.66),
    (0.637, 0.5, None),
    (INF, 0.11, 1.52),
    (INF, 0.325, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10976524B2/example-4")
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
