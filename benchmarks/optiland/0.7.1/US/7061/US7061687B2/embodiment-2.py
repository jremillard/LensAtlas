"""Zoom lens, 6 elements, 2.3 to 6.44 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.12  # no value depends on it

POSITIONS = {  # d4, d8, d12, d14
    1: (3.64, 0.526, 0.75, 0.35),
    2: (1.444, 0.34, 3.134, 0.35),
    3: (0.338, 0.506, 4.073, 0.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.0072013, -0.022554, 0.012307, -0.0045309),
    4: (-1.004, -0.026277, -0.023169, 0.008856, -0.0027069),
    6: (0.49702, -0.029441, 0.00045549, -0.014524, 0.00994),
    9: (0.0, 0.05245, -0.048536, 0.018524, -0.13847),
    10: (0.0, 0.0815, -0.021606, 0.22104, -0.019621),
    11: (0.0, -0.056342, -0.15751, 0.20427, 0.0024562),
    12: (0.0, -0.05482, -0.053104, 0.026962, 0.034146),
}  # fmt: skip


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (5.031, 0.5, 1.487),  # 1
        (1.4, 0.8, None),
        (147.904, 0.624713, 1.51386),
        (32.489, d4, None),
        (INF, 0.170371, None),  # 5
        (2.471, 0.947441, 1.6935),
        (-1.374, 0.45, 1.78541),
        (-2.662, d8, None),
        (23.745, 0.5, 1.82114),
        (2.545, 1.24006, None),  # 10
        (-3.977, 0.50005, 1.51386),
        (-4.0, d12, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061687B2/embodiment-2")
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
