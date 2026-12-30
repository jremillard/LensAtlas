"""Zoom lens, 8 elements, 5.02898 to 14.52092 mm, f/2.6544 to 4.5079. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (14.6186, 3.75585, 3.16733),
    2: (7.39251, 8.20107, 5.96897),
    3: (1.8, 4.39975, 15.38987),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00032165, -9.1756e-07, 4.1788e-09),
    8: (0.0, -0.00012083, 1.1516e-07, -2.9381e-08),
    16: (0.0, 0.0013137, -2.0878e-05, 4.9397e-07),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-14.2761, 5.1, 1.50913),  # 1
        (INF, 5.7941, 1.50913),
        (INF, 2.1, None),
        (-6.4892, 0.8, 1.64),
        (-84.1654, 1.1935, 1.84666),  # 5
        (-16.8306, d6, None),
        (INF, 0.4, None),
        (34.9225, 1.4006, 1.7433),
        (-15.2934, 0.15, None),
        (6.121, 3.3481, 1.618),  # 10
        (27.4556, 0.8, 1.84666),
        (4.9467, d12, None),
        (13.638, 1.4415, 1.51633),
        (-143.7586, d14, None),
        (-19.5436, 1.3641, 1.58913),  # 15
        (-7.1346, 0.8, None),
        (INF, 1.05, 1.54771),
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 0.9669, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7365910B2/example-12")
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
