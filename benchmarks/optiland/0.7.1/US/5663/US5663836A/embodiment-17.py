"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (31.169, 38.6),
    2: (13.244, 51.5),
    3: (1.939, 71.7),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 7.8586e-06, -1.7455e-08, 2.281e-11),
    4: (0.0, -4.7697e-06, -3.6401e-08, -4.9533e-11),
    6: (0.0, -1.9816e-06, -3.2131e-08, 4.0585e-10),
    11: (0.0, -9.5797e-05, -4.6194e-07, -7.605e-09),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (145.369, 1.8, 1.7859),  # 1
        (16.084, 7.11, None),
        (32.961, 3.8, 1.80518),
        (84.351, d4, None),
        (INF, 1.0, None),  # 5
        (13.648, 3.24, 1.497),
        (39.702, 0.81, None),
        (28.979, 5.03, 1.58904),
        (-34.558, 1.5, 1.78472),
        (516.174, 5.19, None),  # 10
        (-53.58, 1.8, 1.72),
        (4857.641, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-17")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
