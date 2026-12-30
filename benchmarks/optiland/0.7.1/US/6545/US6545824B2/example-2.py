"""Lens with several focus positions, 11 elements, 35.35 to 32.43 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d21
    1: (INF, 9.164, 10.964, 57.99746),
    2: (313.1243, 11.073, 9.056, 57.99663),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 2.898e-06, -6.016e-10, -1.043e-11),
    21: (0.0, 4.805e-06, 7.12e-09, -1.293e-11),
}  # fmt: skip


def rows(d7, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (62.717, 2.4, 1.72916),  # 1
        (24.747, 8.97, None),
        (59.955, 2.4, 1.72916),
        (24.755, 0.2, 1.53256),
        (20.868, 8.459, None),  # 5
        (166.499, 2.0, 1.7725),
        (109.654, d7, None),
        (91.029, 8.0, 1.80518),
        (2319.019, 2.569, None),
        (35.31, 11.0, 1.53996),  # 10
        (-29.513, 2.0, 1.801),
        (-44.821, d12, None),
        (110.52, 3.435, 1.497),
        (-57.66, 0.58, None),
        (-32.433, 1.5, 1.8061),  # 15
        (-194.75, 2.0, None),
        (INF, 7.241, None),
        (78.614, 3.0, 1.80518),
        (39.776, 1.064, None),
        (102.375, 3.87, 1.58636),  # 20
        (-39.58, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545824B2/example-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
