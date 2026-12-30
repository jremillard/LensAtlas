"""Zoom lens, 12 elements, 5.51 to 49.97 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d24
    1: (0.9, 17.658, 8.061, 2.735, 2.494),
    2: (12.356, 6.202, 3.344, 7.452, 2.494),
    3: (17.758, 0.8, 9.674, 1.122, 2.494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-3.4095, 9.5584e-07, -2.4827e-06, 1.0298e-07, -1.478e-09),
    15: (1.2205, -7.2115e-05, 3.7606e-06, -8.2193e-08, 1.1348e-09),
    16: (0.0, 5.652e-05, 1.4912e-06, 0.0, 0.0),
    19: (-5.0, 0.00051207, -9.6104e-06, 1.4548e-07, -1.9913e-09),
    20: (0.0, 6.0733e-05, -1.9945e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (55.2831, 0.8, 1.92286),  # 1
        (25.0792, 2.852, 1.755),
        (6503.5062, 0.2, None),
        (23.0951, 1.911, 1.8042),
        (82.1129, d5, None),  # 5
        (82.1129, 0.4, 1.883),
        (8.9664, 1.755, None),
        (-9.7326, 0.4, 1.835),
        (11.0265, 1.602, 1.92286),
        (-58.8098, d10, None),  # 10
        (INF, 1.7, None),
        (22.1061, 3.124, 1.7433),
        (-8.214, 0.6, 1.8061),
        (-87.3704, d14, None),
        (21.3761, 2.402, 1.48749),  # 15
        (-15.9699, d16, None),
        (77.4936, 0.5, 1.835),
        (13.072, 1.552, None),
        (10.3455, 2.947, 1.6935),
        (-24.5154, 2.588, None),  # 20
        (-28.9543, 0.5, 1.92286),
        (50.0, 3.255, None),
        (INF, 2.05, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116489B2/example-3")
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
