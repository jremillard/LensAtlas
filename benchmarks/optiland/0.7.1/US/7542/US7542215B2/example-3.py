"""Zoom lens, 5 elements, 5.9 to 9.5 mm, f/2.97 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.88667, 6.71122, 2.219856),
    2: (5.98922, 9.27241, 2.21998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7285, 0.0003019, -1.8369e-07, 1.7019e-07, -2.1149e-09),
    6: (-100.0, 0.001529, 3.7843e-06, -3.1287e-06, -8.7885e-08),
    10: (-1.8775, -0.00052515, -8.7225e-06, 1.1598e-05, 8.707e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (42.3978, 1.0, 1.85135),  # 1
        (5.0211, 1.5741, None),
        (7.7993, 1.6, 1.84666),
        (17.1249, d4, None),
        (4.8678, 1.8, 1.6935),  # 5
        (295.5644, 0.1129, None),
        (35.0414, 1.7251, 1.84666),
        (5.3343, 0.5199, None),
        (-157.7674, 1.0, 1.6935),
        (-7.547, d10, None),  # 10
        (INF, 0.6, 1.5168),
        (INF, 0.4, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542215B2/example-3")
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
