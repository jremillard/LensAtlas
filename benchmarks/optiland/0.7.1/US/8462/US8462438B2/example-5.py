"""Projection lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, -0.039105, 0.17217, -0.61172, 1.0376, -0.076001, -0.90619, -0.56833, 0.60589, 1.3695, 0.4157, -1.7734, 0.21689),
    4: (0.0, -0.019138, -0.25451, 0.54005, -0.93507, 0.078749, 0.90565, 0.18419, -1.7284, -2.2616, 2.0639, 8.6452, -8.8594),
    14: (0.0, 0.0, -0.018829, -0.090656, 0.0051486, -0.0027515, -0.033345, -0.042242, 0.012658, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, 0.011233, -0.068991, -0.065641, 0.064661, -0.043443, -0.039083, 0.023082, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.192, 0.09, 1.5163),  # 1
    (0.956, 0.31, None),
    (2.123, 0.13, 1.491),
    (0.929, 1.19, None),
    (INF, 0.18, None),  # 5
    (1.843, 0.27, 1.7234),
    (-8.169, 1.29, None),
    (-1.022, 0.06, 1.7847),
    (3.347, 0.03, None),
    (5.695, 0.45, 1.6031),  # 10
    (-1.23, 0.12, None),
    (2.407, 0.55, 1.4875),
    (-1.988, 0.01, None),
    (1.858, 0.26, 1.491),
    (4.989, 0.57, None),  # 15
    (INF, 1.54, 1.5163),
    (INF, -0.01438669, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462438B2/example-5")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
