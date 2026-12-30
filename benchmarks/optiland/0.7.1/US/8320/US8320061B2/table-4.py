"""Miniature camera lens, 4 elements, 2.1 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.9528, 0.0337, -0.3378, 0.8674, -1.1926),
    2: (0.0, -0.0133, 0.2631, -0.2321, 0.0166),
    3: (-0.4449, 0.0234, 1.0304, -1.2914, 0.8898),
    4: (5.6025, -0.124, 0.3135, -0.2691, 0.1051),
    5: (0.0, 0.0308, -0.1017, 0.2053, -0.096),
    6: (-0.8711, 0.2, -0.0737, 0.0745, -0.0043),
    7: (-4.5543, -0.1278, -0.0222, 0.0558, -0.0368),
    8: (-3.101, -0.1884, 0.1247, -0.0558, 0.0081),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.16, 0.94, 1.54),  # 1
    (-1.09, 0.16, None),
    (-0.73, 0.3, 1.63),
    (-2.81, 0.05, None),
    (-2.09, 0.65, 1.53),  # 5
    (-0.77, 0.05, None),
    (1.16, 0.47, 1.53),
    (0.67, 0.42, None),
    (INF, 0.21, 1.52),
    (INF, 0.37, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8320061B2/table-4")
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
