"""Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.2 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.9096, 9.389629),
    2: (3.6919, 40.747638),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00014762, -4.2063e-07, -1.372e-08, 2.3318e-10, -1.8888e-12),
    3: (0.0, 0.00011108, -5.5473e-07, 2.5936e-08, -7.4807e-10, 6.1603e-12),
    8: (0.0, 4.0249e-05, -7.5828e-07, 4.3302e-08, -8.475e-10, 5.8702e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (47.1349, 2.97, 1.7847),  # 1
        (19.6648, 2.58, None),
        (15.9031, 1.79, 1.52542),
        (13.1042, 1.38, None),
        (30.8244, 3.07, 1.58913),  # 5
        (-13.33, 0.96, None),
        (INF, d7, None),
        (-63.0842, 2.86, 1.58423),
        (-28.7502, 5.25, None),
        (-12.2691, 1.88, 1.83481),  # 10
        (-71.1426, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5654830A/example-1")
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
print(json.dumps(out))
