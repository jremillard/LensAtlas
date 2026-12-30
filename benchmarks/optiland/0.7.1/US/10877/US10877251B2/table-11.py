"""Wide-angle lens, 6 elements, 1.212 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.041497, -0.015625, 0.0022025, -0.00011031, 0.0),
    4: (-0.59384, 0.090286, 0.033391, -0.025722, 0.0027371, 0.0),
    5: (0.0, 0.019561, 0.00093475, -0.0025432, -0.0024956, 0.0),
    6: (0.0, 0.0072756, 0.0057725, -0.014023, 0.0042448, 0.0),
    8: (0.0, 0.0096009, -0.012195, 0.0099662, -0.001613, 0.0),
    9: (0.0, 0.14833, 0.049579, -0.084333, 0.047589, 0.0),
    10: (0.0, 0.0034507, 0.11315, -0.10935, 0.032839, 0.0),
    11: (0.0, -0.15926, 0.088791, -0.032109, 0.0034126, 0.0),
    12: (0.0, -0.090759, 0.012525, 0.003672, -0.001355, 0.0),
    13: (-0.43112, 0.020741, -0.0043675, 0.0022668, -0.0019499, 0.0005428),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.635, 1.3, 1.589),  # 1
    (3.3, 2.15, None),
    (59.015, 0.7, 1.544),
    (1.505, 1.239, None),
    (170.395, 1.1, 1.64),  # 5
    (-3.358, 0.6, None),
    (INF, 0.3, None),
    (4.696, 1.0, 1.544),
    (-1.322, 0.1, None),
    (-2.02, 0.6, 1.64),  # 10
    (1.813, 0.1, None),
    (2.068, 1.72, 1.544),
    (-1.815, 1.537, None),
    (INF, 0.7, 1.5168),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877251B2/table-11")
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
