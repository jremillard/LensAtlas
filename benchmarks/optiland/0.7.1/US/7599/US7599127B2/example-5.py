"""Zoom lens, 5 elements, 5.95 to 17 mm, f/2.9 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (11.22762, 8.72004, 0.545216),
    2: (4.66186, 12.19693, 0.54534),
    3: (0.68998, 18.20636, 0.545676),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1842, -0.00065492, -4.9988e-05, 1.7479e-06, -1.3986e-07),
    5: (-0.6169, 0.00018811, 2.9052e-05, 0.0, 0.0),
    6: (0.0, 0.0026076, -7.4667e-05, 9.4235e-07, 0.0),
    11: (2.382, -0.00016692, 7.1725e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (169.5207, 1.0, 1.8061),  # 1
        (4.3036, 1.6, None),
        (7.9259, 1.6, 1.80809),
        (24.6773, d4, None),
        (4.067, 2.0, 1.6935),  # 5
        (-15.8434, -0.1, None),
        (INF, 0.2, None),
        (24.7895, 0.8, 2.0033),
        (3.8309, 0.7, None),
        (-68.6946, 1.2, 1.58332),  # 10
        (-6.1314, d11, None),
        (INF, 0.76, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7599127B2/example-5")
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
