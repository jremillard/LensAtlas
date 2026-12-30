"""Infrared projection lens, 3 elements, 4.99 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.2742, 0.013875, 0.052786, -0.65696, 2.9206, -6.0432, 6.1794, -2.5428),
    4: (-169.11, 0.13776, -0.2029, 0.27933, 0.43081, -2.8168, 4.1303, -2.1983),
    5: (-34.863, -2.7815, 38.359, -667.69, 8284.0, -64380.0, 272030.0, -472000.0),
    6: (1.3533, 2.1378, -13.383, -154.77, 9030.2, -141890.0, 991280.0, -2600000.0),
    7: (-104.2, -1.6499, 14.976, -141.23, 894.39, -3458.0, 7131.4, -5877.3),
    8: (-1.6517, -0.60543, 1.9897, -12.642, 38.353, -61.002, 37.651, -0.75),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.475, None),  # 1
    (INF, -0.475, None),
    (0.95, 0.729, 1.6125),
    (6.244, 0.688, None),
    (-1.054, 0.25, 1.6125),  # 5
    (0.671, 0.592, None),
    (-1.931, 0.708, 1.6125),
    (-0.747, 0.542, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009679B2/embodiment-5")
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
