"""Zoom lens, 7 elements, 3.66 to 14.2 mm, f/2.82 to 5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.08, 1.32, 1.27, 3.29),
    2: (3.28, 2.57, 7.4, 2.53),
    3: (1.28, 2.38, 14.39, 2.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.16473, 0.000614057, 1.43063e-05, -4.22062e-07, 8.26115e-09),
    3: (-0.81106, 0.000111238, 5.60552e-06, -1.86803e-07, 3.88923e-09),
    5: (0.147932, 5.61479e-05, 4.26195e-05, -7.63667e-06, 9.7079e-07),
    9: (-154.019, -0.00243592, -0.00013408, 1.38647e-05, -2.19415e-06),
    13: (0.0, -0.00011287, 3.87531e-06, -1.09143e-07, 3.02799e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (55.748, 1.05, 1.864),  # 1
        (4.639, 2.79, None),
        (9.982, 1.5, 2.10225),
        (15.905, d4, None),
        (5.263, 1.56, 1.7725),  # 5
        (-125.715, 0.61, None),
        (-9.506, 0.8, 1.84666),
        (33.292, 1.0, None),
        (37.457, 1.03, 1.59201),
        (-6.58, d10, None),  # 10
        (-85.645, 0.8, 1.8061),
        (13.856, d12, None),
        (18.432, 1.4, 1.7725),
        (-52.076, d14, None),
        (INF, 0.3, 1.51633),  # 15
        (INF, 0.62, None),
        (INF, 0.5, 1.51633),
        (INF, 0.49, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8482861B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
