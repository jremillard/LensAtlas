"""Wide-angle lens, 5 elements, 2.84 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.006442, 0.0001142),
    2: (0.0, 0.01344, 0.0006217),
    3: (0.0, 0.03626, -0.003623),
    4: (0.0, 0.01823, -0.008231),
    5: (0.0, -0.007997, 0.0004921),
    6: (0.0, 0.006233, -0.0001225),
    8: (0.0, 0.01622, -0.003214),
    9: (0.0, 0.03151, -0.003623),
    10: (0.0, 0.06891, 0.004085),
    11: (0.0, 0.04243, 0.01005),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.498, 0.6, 1.535),  # 1
    (22.066, 0.606, None),
    (100.433, 0.6, 1.535),
    (1.948, 2.326, None),
    (-7.794, 1.205, 1.535),  # 5
    (-2.488, 1.051, None),
    (INF, 0.381, None),
    (2.571, 1.308, 1.535),
    (-1.929, 0.1, None),
    (-1.596, 0.346, 1.614),  # 10
    (-6.276, 0.7, None),
    (INF, 0.7, 1.517),
    (INF, 1.552, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291801B2/table-3")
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
