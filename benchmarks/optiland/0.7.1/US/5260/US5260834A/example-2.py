"""Zoom lens, 7 elements, 7.73 to 19.64 mm, f/2.02 to 2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d20
    1: (0.763, 7.173, 4.36, 4.294, 0.999749),
    2: (4.687, 3.249, 2.987, 5.667, 0.999792),
    3: (7.136, 0.801, 0.797, 7.856, 0.999842),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00080069, -1.264e-05, -1.0605e-06, 5.2813e-09),
    14: (0.0, -5.9282e-05, -4.0714e-05, 3.4334e-06, 4.7012e-07),
}  # fmt: skip


def rows(d4, d8, d9, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (13.3135, 0.8487, 1.84666),  # 1
        (9.4848, 1.1664, None),
        (42.3271, 2.3077, 1.6968),
        (-19.4338, d4, None),
        (-11.5165, 0.6988, 1.6968),  # 5
        (8.0295, 0.0317, None),
        (6.968, 1.4673, 1.84666),
        (12.2532, d8, None),
        (INF, d9, None),
        (5.5206, 3.216, 1.6935),  # 10
        (-17.8955, 0.1117, None),
        (14.1507, 0.6999, 1.84666),
        (4.3953, 0.5538, None),
        (9.8984, 1.6768, 1.6935),
        (241.3552, d15, None),  # 15
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),
        (INF, 0.45, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260834A/example-2")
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
