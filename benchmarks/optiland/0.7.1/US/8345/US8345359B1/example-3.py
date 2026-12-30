"""Miniature camera lens, 3 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.4138, 0.08342, 0.06263, -0.31799, 1.02811, -1.31985, 0.70862, 0.0),
    2: (10.7754, 0.33252, -0.73958, 2.43129, -4.51461, 5.63367, -5.04587, 0.0),
    4: (14.1972, -0.23491, -2.34907, 16.64228, -28.04916, -13.52066, -0.91731, 0.0),
    5: (-0.8615, 0.2899, -0.87926, 1.45126, -1.39766, 0.11436, 0.60182, 0.0),
    6: (-13.9079, -0.61484, 0.37471, -0.05753, -0.02883, 0.05163, -0.03074, 0.00475),
    7: (-4.4099, -0.3288, 0.24323, -0.1217, 0.03321, -0.00516, 0.00136, -0.00033),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.795, 0.578, 1.58),  # 1
    (3.51, 0.243, None),
    (INF, 0.153, None),
    (-3.801, 1.236, 1.56),
    (-0.6, 0.081, None),  # 5
    (2.389, 0.427, 1.6),
    (0.643, 0.609, None),
    (INF, 0.3, 1.517),
    (INF, 0.05, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345359B1/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
