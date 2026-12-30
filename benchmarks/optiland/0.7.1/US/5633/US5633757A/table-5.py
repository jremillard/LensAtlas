"""Projection lens for a television tube, 85 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.35068, -1.8379e-07, -4.7515e-10, 6.4348e-14, 1.5099e-17),
    2: (3.28379, -4.1059e-07, -3.9179e-10, 6.7282e-14, 4.637e-18),
    7: (-9.75709, 6.4591e-07, 1.7801e-11, 1.1137e-12, -5.4687e-16),
    8: (10.06411, 1.9537e-06, 6.5521e-10, 8.4533e-13, -2.259e-16),
    9: (0.31927, -1.9883e-06, 2.417e-09, -1.6435e-12, 6.3355e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (79.5517, 6.3, 1.4915),  # 1
    (105.27984, 20.172, None),
    (INF, 12.0, None),
    (71.0, 25.888, 1.603),
    (-95.0, 3.6, 1.81965),  # 5
    (-154.15415, 11.132, None),
    (-389.26313, 7.422, 1.4915),
    (-129.66159, 34.146, None),
    (-45.0, 3.3, 1.5),
    (-48.0, 8.5, 1.435),  # 10
    (INF, 13.0, 1.563),
    (-350.0, -0.35, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633757A/table-5")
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
