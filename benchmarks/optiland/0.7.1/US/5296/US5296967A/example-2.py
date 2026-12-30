"""Wide angle projection television lens, 74.81 mm F/0.98, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 773.2231  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1857e-06, -5.9949e-10, 7.3505e-14, 2.8521e-17, 3.7614e-21, 2.3315e-24),
    2: (0.0, -2.107e-07, 4.0899e-10, -6.8147e-13, 1.093e-15, -6.9553e-19, 1.6389e-22),
    3: (0.0, 1.5162e-06, 3.8946e-11, -2.4176e-13, -1.7906e-17, -5.2558e-21, -3.1562e-25),
    4: (0.0, 1.2987e-06, -5.2083e-10, 4.817e-14, -3.6589e-17, -6.7738e-21, 8.8584e-24),
    7: (0.0, 1.5559e-06, 3.0835e-10, -3.9575e-13, 3.3409e-16, 1.7969e-19, -2.0574e-22),
    8: (0.0, 1.0035e-06, 3.6892e-10, -3.4405e-13, 8.6351e-17, 1.9554e-19, 1.8083e-22),
    9: (0.0, -7.2694e-07, -4.3263e-09, 1.0695e-11, -1.5654e-14, 1.1131e-17, -2.5901e-21),
    10: (0.0, -5.2954e-07, 1.3193e-09, -4.7572e-12, 8.8568e-15, -7.8968e-18, 3.2523e-21),
    11: (0.0, -6.361e-06, 1.5988e-08, -3.1292e-11, 3.26e-14, -1.7221e-17, 3.3709e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (82.1238, 8.0, 1.49354),  # 1
    (150.1071, 11.73334, None),
    (-120.5126, 8.0, 1.49354),
    (-117.3231, 1.0, None),
    (69.0, 27.0, 1.59142),  # 5
    (-145.4355, 1.0, None),
    (-637.2584, 4.5, 1.49354),
    (512.7397, 8.21973, None),
    (-1560.8311, 7.0, 1.49354),
    (-104.4605, 25.28039, None),  # 10
    (-41.8838, 4.0, 1.49354),
    (-42.7, 9.0, 1.443),
    (INF, 14.6, 1.566),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296967A/example-2")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
