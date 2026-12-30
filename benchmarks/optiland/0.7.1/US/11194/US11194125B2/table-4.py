"""Miniature camera lens, 3 elements, 3.97 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1722, 0.01013, 0.031592, -0.059786, 0.058256, 1.3141, -6.1681, 12.893, -13.136, 5.4189),
    2: (10.4413, 0.014527, -0.081497, 0.7928, -5.0532, 19.699, -48.443, 73.027, -61.545, 22.386),
    3: (-94.1421, -0.8232, 7.6169, -82.851, 721.91, -4730.3, 20741.0, -55860.0, 80920.0, -45940.0),
    4: (-99.0, 0.46484, 0.68695, -16.727, 194.14, -1476.6, 7150.4, -21210.0, 35033.0, -24621.0),
    5: (-34.0553, 0.037363, -0.1689, 1.5377, -7.3089, 21.522, -38.487, 40.585, -23.16, 5.5097),
    6: (-99.0, -0.05214, -0.15707, 0.73896, -2.5958, 5.6549, -7.3791, 5.5833, -2.2318, 0.36138),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.975, 0.6147, 1.53),  # 1
    (3.1253, 0.7123, None),
    (-2.3178, 0.24, 1.62),
    (INF, 0.6034, None),
    (-5.6195, 0.3126, 1.53),  # 5
    (INF, 0.4075, None),
    (INF, 0.21, 1.52),
    (INF, 0.4043, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11194125B2/table-4")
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
