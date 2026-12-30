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
    1: (10.2609, 9.071654),
    2: (2.7, 39.883623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00010462, -3.2445e-07, -4.2618e-08, 7.4143e-10, -6.6159e-12),
    3: (0.0, 2.4337e-06, 5.9652e-07, -1.4084e-08, 2.2791e-10, -2.2537e-12),
    8: (0.0, 0.00010282, -1.1596e-06, 7.3822e-08, -1.356e-09, 1.0032e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (19.7735, 2.82, 1.84666),  # 1
        (11.4136, 2.53, None),
        (12.728, 1.95, 1.6727),
        (15.8246, 1.19, None),
        (566.7798, 3.22, 1.58913),  # 5
        (-11.1298, 1.81, None),
        (INF, d7, None),
        (-65.4909, 5.42, 1.58423),
        (-29.6285, 3.38, None),
        (-9.6946, 1.5, 1.83481),  # 10
        (-29.2649, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5654830A/example-5")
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
