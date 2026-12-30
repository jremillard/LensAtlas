"""Wide-angle lens, 5 elements, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-12.3472, 0.010156, -0.0014977, 0.0001482, -8.8274e-06, 3.0248e-07, -5.262e-09, 3.4787e-11),
    2: (-19.0583, 0.0097091, -0.0024556, 0.0004254, -4.4346e-05, 2.6869e-06, -8.6024e-08, 1.1185e-09),
    3: (3.4834, 0.050675, -0.10399, 0.085904, -0.041348, 0.011657, -0.0017798, 0.00011218),
    4: (-0.2546, -0.098009, 0.22559, -0.54619, 0.92848, -0.90115, 0.46089, -0.09507),
    5: (-99.0, -0.0048695, -0.019755, 0.025941, -0.021526, 0.010056, -0.0022828, 0.00019711),
    6: (2.4926, -0.0035884, -0.02743, 0.020257, -0.011456, 0.0043734, -0.00097333, 9.1202e-05),
    7: (-4.1795, 0.013251, -0.017221, 0.0077291, -0.001959, 0.00029088, -2.2677e-05, 6.8497e-07),
    8: (-1.4485, -0.013452, 0.015465, -0.0077917, 0.0022246, -0.00036746, 3.334e-05, -1.2833e-06),
    9: (-0.8164, -0.032401, 0.0093521, -0.0070611, 0.0020442, -0.00028026, 1.8974e-05, -5.1376e-07),
    10: (-1.7193, 0.0093496, -0.013, 0.002126, -2.3146e-05, -3.4319e-05, 4.8825e-06, -2.1859e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.0178, 1.0254, 1.53),  # 1
    (-2.325, 0.1872, None),
    (4.488, 0.5, 1.53),
    (1.4897, 1.1108, None),
    (-163.6047, 1.2704, 1.53),  # 5
    (-4.092, 0.1113, None),
    (5.1862, 2.3778, 1.53),
    (-2.5638, 0.03, None),
    (1.7808, 0.8141, 1.62),
    (1.4765, 1.0924, None),  # 10
    (INF, 0.21, 1.51),
    (INF, 0.3499, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996439B2/embodiment-4")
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
