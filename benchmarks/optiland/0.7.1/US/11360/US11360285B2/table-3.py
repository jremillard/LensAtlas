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
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.038077, -0.00905, 0.000906, -3.5e-05),
    4: (0.0, 0.036319, 0.007743, -0.0113, 0.002216),
    5: (0.0, 0.001981, 0.007313, -0.00387, 0.000506),
    6: (0.0, 0.036503, 0.005721, 0.0, 0.0),
    8: (0.0, 0.020138, 0.000255, 0.0, 0.0),
    9: (0.0, 0.003421, -0.00013, -0.00081, 0.000216),
    10: (0.0, 0.001956, -0.00224, 0.000458, -8.1e-05),
    11: (0.0, -0.01927, 0.020429, -0.00499, 0.000478),
    12: (0.0, -0.00859, 0.014604, -0.0039, 0.000434),
    13: (0.0, 0.023554, -0.0051, 0.000495, -2.2e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.12, 0.622, 1.7725),  # 1
    (3.132, 1.253, None),
    (23.154, 0.694, 1.5311),
    (2.16, 0.698, None),
    (3.684, 2.8, 1.6612),  # 5
    (5.601, 0.319, None),
    (INF, 0.177, None),
    (58.845, 2.091, 1.618),
    (-2.654, 0.1, None),
    (4.258, 2.631, 1.5348),  # 10
    (-2.417, 0.043, None),
    (-2.399, 1.368, 1.6328),
    (-8.176, 0.5, None),
    (INF, 0.4, 1.5168),
    (INF, 1.312, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11360285B2/table-3")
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
