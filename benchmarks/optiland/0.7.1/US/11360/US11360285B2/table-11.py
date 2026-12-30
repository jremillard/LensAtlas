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
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.015434, -0.002116, 0.00015, -4e-06),
    4: (0.0, 0.012125, 0.003874, 0.002595, -0.000985),
    5: (0.0, 0.010111, 0.008928, -0.001295, 0.000102),
    6: (0.0, 0.027193, 0.005965, 0.0, 0.0),
    8: (0.0, 0.001671, -0.03033, 0.027011, -0.034769),
    9: (0.0, 0.084583, -0.077767, 0.041918, -0.011029),
    10: (0.0, 0.06687, -0.074507, 0.030336, -0.006024),
    11: (0.0, 0.031499, -0.011608, 0.003965, -0.00062),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.698, 0.75, 1.7725),  # 1
    (3.293, 2.243, None),
    (-6.743, 0.778, 1.5348),
    (1.887, 1.078, None),
    (4.235, 1.726, 1.6612),  # 5
    (-21.574, 0.847, None),
    (INF, 0.0, None),
    (6.955, 1.417, 1.5348),
    (-1.497, 0.1, None),
    (-2.466, 0.5, 1.6612),  # 10
    (8.001, 0.1, None),
    (5.972, 1.653, 1.7725),
    (-3.506, 0.1, None),
    (INF, 0.4, 1.5168),
    (INF, 2.312, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11360285B2/table-11")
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
