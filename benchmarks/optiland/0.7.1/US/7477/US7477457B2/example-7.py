"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.72, 10.75, 2.76, 2.86),
    2: (4.59, 3.7, 8.58, 3.06),
    3: (13.25, 0.68, 9.98, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000208796, -7.65961e-06, 1.42959e-07, -1.03287e-09),
    6: (0.0, 9.25739e-05, 2.37928e-05, -1.56581e-06, 2.3377e-08),
    10: (13.662, -0.000204807, -2.93679e-06, 7.51268e-08, 0.0),
    12: (0.0, -0.000947047, -9.73137e-06, -9.44664e-07, 2.30496e-07),
    13: (0.0, 0.000555221, -3.1666e-06, -3.51784e-07, 2.04855e-07),
    17: (0.0, 2.11262e-05, 1.081e-05, -3.55468e-07, 5.58942e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (23.679, 0.81, 1.94595),  # 1
        (16.309, 0.2, None),
        (17.975, 3.03, 1.883),
        (652.312, d4, None),
        (-57.513, 0.82, 1.883),  # 5
        (6.169, 2.64, None),
        (-172.005, 1.92, 2.10227),
        (-18.412, 0.11, None),
        (-15.586, 0.8, 1.883),
        (-47.805, d10, None),  # 10
        (INF, 0.1, None),
        (5.447, 2.7, 1.58913),
        (-10.9, 0.1, None),
        (5.577, 1.35, 1.59201),
        (13.324, 0.8, 2.00069),  # 15
        (3.452, d16, None),
        (19.617, 2.07, 1.7433),
        (-26.823, d18, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.36, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477457B2/example-7")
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
