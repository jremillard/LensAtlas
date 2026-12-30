"""Miniature camera lens, 5 elements, 3.392 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.12228, -0.020268, -0.0032093, -0.062545, 0.014958, -0.077274, 0.0),
    2: (-84.005, 0.010595, -0.024612, -0.048359, -0.32281, 0.44865, 0.0),
    4: (226.65, 0.038853, 0.16968, -0.50896, 0.64475, -0.18144, 0.0),
    5: (-7.1177, 0.11323, 0.27285, -0.53768, 0.71675, 0.013115, 0.0),
    6: (-2860.1, -0.015415, -0.098918, 0.21313, -0.21624, -0.15116, 0.0),
    8: (-165.2, -0.053759, 0.028354, -0.23139, 0.07561, 0.17044, -0.20452),
    9: (17.746, -0.01602, -0.0033696, -0.031589, 0.032587, -0.019109, 0.0044184),
    10: (-15.904, -0.24114, 0.07061, 0.014387, -0.0078137, 0.00032546, 0.00012257),
    11: (-7.1275, -0.14281, 0.057939, -0.021812, 0.0040942, -0.00027102, 5.7266e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2808, 0.6395, 1.53556),  # 1
    (-4.8972, 0.0, None),
    (INF, 0.04, None),
    (15.6941, 0.3, 1.64),
    (1.7578, 0.2366, None),  # 5
    (14.5247, 0.355, 1.53556),
    (INF, 0.3158, None),
    (-3.3848, 0.4651, 1.64),
    (-6.0164, 0.055, None),
    (1.4852, 0.5598, 1.53556),  # 10
    (1.2161, 0.1592, None),
    (INF, 0.3, 1.62),
    (INF, 0.484, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465193B2/embodiment-1")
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
