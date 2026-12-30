"""Zoom lens, 11 elements, 28.8 to 87 mm, f/3.6 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18, d22
    1: (13.4338, 0.7336, 12.4373, 9.5608),
    2: (7.4338, 5.7336, 4.8812, 29.7884),
    3: (1.9338, 11.2336, 0.4062, 59.9849),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.264e-07, -7.078e-09, -2.289e-10, 1.817e-12),
}  # fmt: skip


def rows(d4, d12, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (33.4213, 1.5, 1.80411),  # 1
        (12.9979, 3.2, None),
        (15.9272, 2.4, 1.80518),
        (22.1922, d4, None),
        (42.6658, 1.4, 1.79668),  # 5
        (936.289, 0.1, None),
        (14.5731, 2.5, 1.64),
        (33.1658, 0.6, None),
        (47.7955, 1.0, 1.80518),
        (16.1864, 1.8, None),  # 10
        (-32.8802, 1.4, 1.64),
        (-20.0007, d12, None),
        (INF, 2.1, None),
        (243.3206, 3.3, 1.56883),
        (-8.0725, 1.0, 1.806),  # 15
        (-14.5159, 1.1, None),
        (-8.4754, 1.6, 1.74443),
        (-9.1758, d18, None),
        (-23.6428, 2.0, 1.80518),
        (-15.681, 3.5, None),  # 20
        (-14.8023, 1.2, 1.80454),
        (-217.9083, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5406416A/embodiment-4")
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
