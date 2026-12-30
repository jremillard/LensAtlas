"""Zoom lens, 13 elements, 4.687 to 55.776 mm, f/2.843 to 2.838. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 27.5, 7.5, 2.0, 2.660739),
    2: (20.745, 7.455, 4.126, 5.374, 2.660828),
    3: (26.5, 1.7, 7.469, 2.301, 2.413956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.000134759, -1.15418e-06, 1.95786e-08, -1.44027e-09),
    14: (-0.392587, -0.000259655, 2.00442e-06, -6.71309e-07, 2.57405e-09),
    15: (-2.56247, -8.58969e-05, 9.52159e-08, -5.51053e-07, 0.0),
    22: (-134.562, -0.000182759, 1.30906e-05, -2.63083e-07, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (54.725, 1.3, 1.84666),  # 1
        (29.679, 6.0, 1.48749),
        (-307.125, 0.15, None),
        (28.212, 3.8, 1.7725),
        (92.607, d5, None),  # 5
        (92.067, 0.7, 1.8061),
        (6.314, 3.55, None),
        (-17.642, 0.7, 1.6968),
        (-70.0, 0.2, None),
        (30.35, 2.5, 1.84666),  # 10
        (-13.036, 1.0, 1.66547),
        (40.0, d12, None),
        (INF, 1.65, None),
        (9.504, 2.5, 1.60602),
        (-17.913, 2.35, None),  # 15
        (26.391, 1.3, 1.48749),
        (-700.0, 0.7, 1.84666),
        (8.314, d18, None),
        (10.867, 1.7, 1.6968),
        (700.0, 1.0, 1.84666),  # 20
        (32.37, 1.8, 1.60602),
        (-34.831, d22, None),
        (INF, 2.7, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6999241B2/example-2")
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
