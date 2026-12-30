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
    1: (11.8481, 8.971785),
    2: (3.1383, 42.050854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00013779, -6.7508e-07, -8.5624e-09, 1.8845e-10, -2.1726e-12),
    3: (0.0, 6.8185e-05, -1.5924e-07, 7.2943e-09, -3.8777e-10, 3.367e-12),
    8: (0.0, 5.3813e-05, -5.1192e-07, 4.0197e-08, -7.7731e-10, 5.4059e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (33.1783, 2.67, 1.7847),  # 1
        (15.4961, 1.72, None),
        (14.3811, 1.89, 1.58423),
        (15.5959, 2.11, None),
        (57.3968, 3.19, 1.58913),  # 5
        (-12.6154, 1.9, None),
        (INF, d7, None),
        (-36.2297, 3.16, 1.58423),
        (-21.908, 4.56, None),
        (-11.097, 1.95, 1.83481),  # 10
        (-38.3569, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5654830A/example-3")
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
