"""Zoom lens, 10 elements, 29.07 to 78.17 mm, f/3.23 to 7.73. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19
    1: (9.61, 9.84, 8.3),
    2: (4.79, 5.56, 23.04),
    3: (0.6, 3.2, 44.24),
}

ASPHERES = {  # surface: K, A4, A6
    10: (6.90687, 3.08614e-05, 2.18977e-07),
    14: (2.35564, 5.94004e-05, 4.35857e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-52.76, 1.0, 1.7725),  # 1
        (53.532, 0.2, None),
        (28.945, 1.0, 1.8061),
        (15.444, 1.83, None),
        (18.976, 5.0, 1.6727),  # 5
        (110.934, d6, None),
        (22.163, 3.5, 1.51633),
        (-131.532, 0.3, None),
        (27.197, 1.5, 1.492),
        (32.606, 1.0, None),  # 10
        (81.793, 1.93, 1.72825),
        (15.868, 6.62, 1.51633),
        (-19.138, d13, None),
        (-34.284, 1.5, 1.492),
        (-38.543, 1.0, None),  # 15
        (-540.102, 5.5, 1.76182),
        (-34.974, 3.4, None),
        (-11.748, 1.2, 1.7725),
        (1029.209, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-1")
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
