"""Zoom lens, 8 elements, 9 to 54 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d10, d16
    1: (3.0, 32.981, 4.685, 21.42207),
    2: (19.853, 16.128, 1.431, 24.67602),
    3: (33.785, 2.196, 2.331, 23.77632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.0001443, 1.3165e-06, -1.5799e-08, 0.0, 0.0),
    8: (0.0, 2.6998e-05, 5.47e-07, -3.4881e-10, 0.0, 0.0),
    14: (0.0, 0.0, 0.0, -4.6725e-09, -5.8777e-11, 4.1227e-13),
    16: (0.0, 0.0001377, 1e-07, 5.8833e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d9, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (54.5471, 2.0, 1.80518),  # 1
        (29.0894, 8.4995, 1.60311),
        (96.5913, 0.1348, None),
        (37.889, 4.8, 1.70154),
        (188.7687, d5, None),  # 5
        (-28.1499, 0.7, 1.883),
        (11.3471, 4.9883, None),
        (-42.3154, 2.0, 1.84666),
        (-19.6032, d9, None),
        (INF, d10, None),  # 10
        (22.4986, 4.2, 1.7495),
        (-62.8512, 5.3368, None),
        (-16.2141, 0.7, 1.84666),
        (45.5717, 0.5731, None),
        (18.4373, 6.5, 1.60311),  # 15
        (-13.0827, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4925280A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
