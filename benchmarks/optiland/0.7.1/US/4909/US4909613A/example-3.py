"""Zoom lens, 11 elements, 38 to 114 mm, f/3.55 to 10.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20
    1: (10.985, 2.427879),
    2: (4.193, 25.477979),
    3: (0.271, 65.398862),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.1276e-06, 3.0103e-08, -4.32715e-10),
    13: (0.0, 3.05607e-06, 1.30471e-07, -1.6649e-09),
}  # fmt: skip


def rows(d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.992, 3.52, 1.80518),  # 1
        (87.504, 2.1, None),
        (-23.323, 1.19, 1.7725),
        (-497.747, 3.86, None),
        (25.048, 2.4, 1.58913),  # 5
        (-38.01, 0.3, None),
        (-28.35, 0.9, 1.834),
        (30.563, 0.3, None),
        (49.772, 2.4, 1.58913),
        (-22.947, 0.2, None),  # 10
        (46.953, 0.9, 1.8061),
        (19.24, 2.4, 1.6968),
        (-37.052, d13, None),
        (-120.953, 3.4, 1.5927),
        (-24.496, 2.4, None),  # 15
        (-29.363, 1.1, 1.7725),
        (86.534, 6.0, None),
        (-15.34, 1.5, 1.8042),
        (146.645, 4.8, 1.84666),
        (-43.91, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4909613A/example-3")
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
