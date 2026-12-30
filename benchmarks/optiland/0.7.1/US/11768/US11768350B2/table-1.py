"""Miniature camera lens, 4 elements, 9.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.49  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.177, 0.000825, -0.00128, 0.00218, -0.00325, 0.00221, -0.000747, 8.08e-05, 1.58e-05, -3.64e-06),
    5: (35.3, 0.0127, -0.00392, -0.0065, 0.0188, -0.0185, 0.0127, -0.00617, 0.00162, -0.000164),
    6: (50.6, -0.0385, 0.0252, -0.00305, 0.000311, 0.000692, -0.000371, -0.00018, -4.14e-05, 4.13e-05),
    7: (0.295, -0.0733, 0.0457, -0.0121, 0.0072, -0.00218, 0.00282, -0.00657, 0.00279, 9.37e-14),
    8: (19.5, 0.0311, -0.0267, 0.0269, -0.0151, 0.00185, 0.0, 0.0, 0.0, 0.0),
    9: (31.3, 0.0191, -0.00447, -0.00641, 0.0183, -0.00951, -0.00856, 0.00659, 2.47e-15, 1.22e-15),
    10: (-1.91, -0.023, 0.00509, -0.000891, 0.00456, -0.00512, 0.00176, 0.000333, 0.0, 0.0),
    11: (1.97, -0.0477, -0.006, 0.0132, -0.0211, 0.0158, -0.00442, 2.49e-12, -2.12e-15, 1.89e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.618, 1.6349),  # 1
    (INF, 1.618, 1.6349),
    (INF, 1.1326, None),
    (2.6732, 1.65, 1.535),
    (-9.9574, 0.0553, None),  # 5
    (-28.9155, 0.6289, 1.615),
    (1.9134, 0.3819, None),
    (5.9194, 0.95, 1.6714),
    (8.1097, 0.15, None),
    (1.9845, 0.6587, 1.615),  # 10
    (2.687, 3.9966, None),
    (INF, 0.2427, 1.5441),
    (INF, 1.0502, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768350B2/table-1")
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
