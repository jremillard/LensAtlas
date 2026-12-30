"""Zoom lens, 10 elements, 39 to 150.3 mm, f/4.63 to 13.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d17
    1: (2.0, 7.34685, 7.11),
    2: (7.33738, 3.78482, 24.54),
    3: (10.05958, 1.61331, 59.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.0073e-05, 6.8256e-08, 1.9309e-09, 4.88e-12),
    4: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    7: (0.0, 2.1236e-06, -1.4352e-06, 1.1201e-07, -2.8256e-09),
    12: (0.0, 6.8933e-05, -1.4455e-06, 2.3666e-08, -1.3155e-10),
    13: (0.0, 0.00027859, -5.0975e-07, -5.1045e-09, 5.8428e-10),
    15: (0.0, 3.3215e-05, -5.7698e-07, 4.285e-11, 1.2363e-11),
}  # fmt: skip


def rows(d3, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (12.8696, 2.95, 1.48749),  # 1
        (-35.3238, 0.8, 1.79389),
        (92.8471, d3, None),
        (-22.4158, 0.9, 1.72916),
        (700.0836, 1.0115, None),  # 5
        (INF, 0.8001, None),
        (36.3333, 2.45, 1.67284),
        (-9.1201, 0.7, 1.80752),
        (-22.0252, 1.7445, None),
        (25.8006, 1.05, 1.80518),  # 10
        (10.8494, 4.6898, 1.48749),
        (-16.4473, d12, None),
        (-8.968, 1.1, 1.78648),
        (-58.1567, 5.0, 1.80518),
        (-14.7728, 0.9315, None),  # 15
        (-12.8419, 1.35, 1.78648),
        (-100.1776, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-6")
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
