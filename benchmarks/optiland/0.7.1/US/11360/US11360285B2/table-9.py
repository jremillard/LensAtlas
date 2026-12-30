"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.007072, -0.000479, 1e-05, 0.0),
    4: (0.0, 0.028431, 0.003074, 0.001761, -0.001496),
    5: (0.0, 0.041547, 0.001255, 0.00032, -0.000336),
    6: (0.0, 0.090281, 0.014834, 0.0, 0.0),
    8: (0.0, 0.050162, 0.008309, -0.007891, 0.0),
    9: (0.0, 0.024197, 0.015536, -0.00749, 0.004248),
    12: (0.0, 0.033415, -0.006158, -0.002173, 0.000603),
    13: (0.0, 0.036963, -0.005087, -0.001664, 0.000279),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.4, 0.758, 1.7725),  # 1
    (3.123, 2.154, None),
    (-8.038, 0.84, 1.5348),
    (2.105, 0.295, None),
    (2.924, 2.2, 1.6612),  # 5
    (3.972, 0.841, None),
    (INF, 0.102, None),
    (5.05, 1.5, 1.5348),
    (-4.111, 0.1, None),
    (5.503, 1.486, 1.7725),  # 10
    (-2.338, 0.121, None),
    (-1.996, 1.0, 1.6612),
    (-4.237, 0.1, None),
    (INF, 0.4, 1.5168),
    (INF, 2.105, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11360285B2/table-9")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
