"""Miniature camera lens, 5 elements, 6.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.000555, 0.00432, 0.0135, -0.0162, 0.00943, 0.0, 0.0),
    2: (-519.0, 0.0511, -0.0176, 0.039, -0.0192, 0.0, 0.0, 0.0),
    3: (24.3, 0.0175, 0.0234, 0.00275, 0.00209, 0.00739, -0.0063, 0.0),
    4: (-0.31, 0.0283, 0.0333, 0.173, -0.331, 0.314, 0.0, 0.0),
    5: (-2.11e+16, -0.188, 0.0203, -0.0347, 0.0733, -0.0507, 0.0, 0.0),
    6: (4.57, -0.138, 0.044, 0.0088, 0.000513, -0.00277, 0.0, 0.0),
    7: (1.07, -0.00908, -0.0309, 0.0162, -0.00274, 0.000192, -6.76e-06, 0.0),
    8: (-57.8, -0.0298, 0.00161, -0.001, 0.000143, 1.22e-05, -4.91e-06, 0.0),
    9: (-74.8, -0.0726, 0.0626, -0.0285, 0.00753, -0.00115, 9.54e-05, -3.38e-06),
    10: (-1.29e+26, -0.136, 0.0777, -0.0235, 0.00392, -0.000326, 1.03e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.386, 0.748, 1.534),  # 1
    (22.58, 0.03, None),
    (10.725, 0.2, 1.658),
    (2.637, 1.274, None),
    (-95.347, 0.28, 1.547),  # 5
    (4.14, 1.347, None),
    (-4.096, 0.3, 1.547),
    (5.645, 0.03, None),
    (6.194, 0.801, 1.642),
    (-122.875, 0.03, None),  # 10
    (INF, 0.11, 1.517),
    (INF, 0.52, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838172B2/table-5")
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
