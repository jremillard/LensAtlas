"""Zoom lens, 8 elements, 4.24 to 12 mm, f/2.8 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.21  # no value depends on it

POSITIONS = {  # d2, d5, d12, d14
    1: (2.013, 6.18, 0.837, 3.4),
    2: (1.068, 3.183, 6.103, 2.04),
    3: (1.46, 0.432, 9.694, 0.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.9887158, -0.0074488106, 0.00077844738, -4.5872806e-05, 1.4030697e-06, -1.6783565e-08),
    2: (-1.0, -0.0086551579, 0.00078137776, -4.0894304e-06, -4.8335223e-06, 2.4636571e-07),
    5: (0.0, 0.0014502427, 3.9880677e-05, 5.136139e-06, 1.9498251e-06, -2.0348965e-07),
    7: (-1.0, -0.00087671866, -0.00026827417, 3.6387222e-05, -2.9468502e-05, 5.4989245e-06),
    11: (2.316358, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (1.115277, 0.017376582, 0.0013473516, 0.00021886545, 6.7748502e-05, -7.7808929e-06),
    13: (0.0, -0.0032903036, 0.00040977156, -4.3176411e-05, -3.161855e-06, 4.0486278e-07),
    14: (1.115277, 0.00079148725, -0.00021741662, 7.063048e-05, -1.2230594e-05, 6.2825963e-07),
}  # fmt: skip


def rows(d2, d5, d12, d14):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.2, 0.9, 1.5435),  # 1
        (2.9, d2, None),
        (4.847, 1.35, 1.7552),
        (6.18, 0.08, 1.52),
        (7.646, d5, None),  # 5
        (INF, 0.17, None),
        (3.82, 0.07, 1.52),
        (3.4, 1.8, 1.772),
        (-3.043, 0.5, 1.648),
        (3.53, 0.3, None),  # 10
        (3.862, 0.8, 1.5247),
        (5.3, d12, None),
        (-320.264, 1.3, 1.5435),
        (-6.8, d14, None),
        (INF, 0.81, 1.5163),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212348B2/embodiment-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
