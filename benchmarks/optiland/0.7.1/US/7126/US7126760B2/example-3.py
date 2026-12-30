"""Zoom lens, 15 elements, 4.641 to 58.328 mm, f/1.667 to 2.858. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d22, d27, d30
    1: (1.0, 35.0, 12.4, 2.0, 3.36464),
    2: (28.134, 7.866, 8.787, 5.613, 3.365398),
    3: (34.5, 1.5, 11.345, 3.055, 3.365915),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.183153, 2.40673e-05, 6.75939e-08, -8.81965e-10),
    11: (0.183153, -2.40673e-05, -6.75939e-08, 8.81965e-10),
    16: (-0.181885, -1.41053e-05, -1.37944e-08, 0.0),
    17: (-0.181885, 1.41053e-05, 1.37944e-08, 0.0),
    26: (-1.39166, -3.03277e-05, 8.13292e-08, 0.0),
    27: (-1.39166, 3.03277e-05, -8.13292e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (350.0, 2.5, 1.84665),  # 1
        (49.958, 7.75, 1.49699),
        (INF, 0.2, None),
        (71.366, 4.9, 1.806),
        (700.0, 0.2, None),  # 5
        (44.149, 5.3, 1.83499),
        (135.024, d7, None),
        (135.024, 1.0, 1.83499),
        (10.141, 6.0, None),
        (-21.351, 1.35, 1.60602),  # 10
        (21.351, 1.35, None),
        (26.142, 3.6, 1.84665),
        (-26.142, 1.0, 1.83401),
        (INF, d14, None),
        (INF, 2.5, None),  # 15
        (24.306, 3.0, 1.5145),
        (-24.306, 0.8, None),
        (INF, 1.05, 1.80518),
        (60.0, 3.5, None),
        (-23.088, 1.0, 1.6968),  # 20
        (23.088, 1.8, 1.84665),
        (INF, d22, None),
        (28.185, 3.0, 1.48749),
        (-28.185, 1.0, 1.84665),
        (55.157, 1.0, None),  # 25
        (15.058, 4.5, 1.5145),
        (-15.058, d27, None),
        (INF, 20.0, 1.58913),
        (INF, 3.0, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126760B2/example-3")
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
