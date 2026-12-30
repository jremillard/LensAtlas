"""Lens with several focus positions, 11 elements, 36 to 36.7 mm, f/3.6 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d20
    1: (INF, 10.11, 57.79937),
    2: (1433.311, 9.178, 58.73153),
    3: (175.1536, 2.522, 65.38792),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 4.304e-06, -2.134e-09, -3.556e-12),
    20: (0.0, 9.007e-06, 8.322e-09, 5.314e-11),
}  # fmt: skip


def rows(d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (53.124, 2.4, 1.7725),  # 1
        (25.971, 9.762, None),
        (78.25, 2.0, 1.72916),
        (23.763, 0.2, 1.527),
        (20.145, 12.571, None),  # 5
        (54.893, 6.437, 1.74),
        (210.588, 1.372, None),
        (132.266, 8.948, 1.53172),
        (-28.702, 9.996, 1.804),
        (-564.709, 0.472, None),  # 10
        (-201.092, 6.024, 1.51454),
        (-33.441, d12, None),
        (31.71, 6.342, 1.48749),
        (-78.83, 1.48, 1.84666),
        (-250.813, 8.802, None),  # 15
        (INF, 9.067, None),
        (85.034, 1.3, 1.84666),
        (42.504, 1.143, None),
        (162.143, 2.861, 1.58636),
        (-97.132, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6490101B2/embodiment-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
