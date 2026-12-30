"""Phone camera lens of three plastic lenses, 4 mm, f/3.5, embodiment 1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.01914, -0.0081536, -0.040794, -0.0066396, -0.16162, -0.00023711, 0.17511, -6.3206e-06, -0.15875),
    3: (0.1404, 0.0070975, -0.091766, -0.00056133, -0.024454, 0.00012952, 0.04773, 2.2237e-05, -0.030505),
    4: (-1.28789, -0.00095074, -0.079996, -0.0015478, 0.28384, -0.0013309, -0.13774, -0.00017186, 0.025106),
    5: (-6.5281, -0.017672, -0.11385, -0.0049264, 0.13833, -0.00048065, -0.037645, 0.0004451, 0.0037511),
    6: (-0.00705, -0.023527, -0.013241, -0.0016968, 0.00048154, 0.0003287, 6.6517e-05, -2.9606e-05, -3.7165e-05),
    7: (-0.04287, -0.025106, -0.0070775, -0.0019717, -0.00041349, 8.5663e-05, 0.00015066, 7.1274e-05, -4.8522e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1436, None),  # 1
    (4.0645, 0.957, 1.5311),
    (-1.6928, 0.5835, None),
    (-0.738, 1.0193, 1.5836),
    (-1.5562, 0.4734, None),  # 5
    (2.7643, 1.4687, 1.5311),
    (4.5084, 1.1161, None),
    (INF, 0.558, 1.5168),
    (INF, 0.0958, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6977779B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
