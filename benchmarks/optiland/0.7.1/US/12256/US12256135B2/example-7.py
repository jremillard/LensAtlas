"""Miniature camera lens, 8 elements, 8.79 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.00316093, -0.0158804, 0.00471244, 0.00224199, -0.00132163, 0.000183096, 0.0, 0.0),
    2: (0.472161, -0.00529217, -0.0176482, 0.0035919, 0.00139866, -0.000459994, -9.37739e-05, 0.0, 0.0),
    11: (0.0, 0.0, -0.0105979, 0.0, -0.00027892, 0.0, 0.000132419, 0.0, -5.02271e-06),
    12: (0.0, 0.0, -0.00508433, 0.0, -0.000311798, 0.0, 0.000112668, 0.0, -4.13907e-06),
    13: (-12.2936, -0.00889814, 0.0098845, -0.00523719, 0.00244515, -0.000659829, 8.11852e-05, 0.0, -7.20367e-07),
    14: (-1.3411, -0.00316936, -0.000116917, 0.00322415, -0.00154999, 0.000373888, -3.18547e-05, 0.0, -6.97583e-08),
    15: (-1.12242, 0.00445348, -0.0235753, 0.0117935, -0.00414295, 0.00101655, -0.000153627, 1.2655e-05, -4.33086e-07),
    16: (-0.608828, 0.00503772, -0.01822, 0.00601578, -0.00143596, 0.000259656, -3.10115e-05, 2.01631e-06, -5.37345e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3586.364, 0.5, 1.58313),  # 1
    (3.305, 0.4, None),
    (6.805, 1.15, 1.72916),
    (-20.438, 0.41, None),
    (INF, 0.92, None),  # 5
    (6.513, 1.36, 1.755),
    (-6.331, 0.11, None),
    (-8.195, 1.51, 1.65844),
    (-3.404, 0.5, 1.738),
    (13.112, 1.15, None),  # 10
    (-10.477, 0.56, 1.535),
    (-12.314, 0.82, None),
    (-4.165, 1.53, 1.535),
    (-4.049, 0.18, None),
    (4.151, 1.87, 1.535),  # 15
    (4.59, 4.082745, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12256135B2/example-7")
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
print(json.dumps(out))
