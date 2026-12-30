"""Zoom lens, 13 elements, 4.69 to 55.731 mm, f/2.84 to 2.829. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d19, d25, d27
    1: (0.7, 27.5, 7.5, 2.0, 2.299667),
    2: (20.733, 7.467, 3.846, 5.654, 2.299723),
    3: (26.5, 1.7, 7.441, 2.059, 2.301615),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-24.0539, -9.44918e-05, -1.74618e-06, -2.30285e-08, -5.5099e-10),
    14: (-0.0339446, -0.000183964, 7.45147e-07, -1.53778e-07, 3.37757e-09),
    25: (0.294679, 0.000144338, 1.40336e-06, -1.25465e-07, 3.72879e-09),
}  # fmt: skip


def rows(d5, d12, d19, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (57.825, 1.3, 1.84666),  # 1
        (30.271, 5.45, 1.48749),
        (-215.251, 0.15, None),
        (26.919, 3.8, 1.7725),
        (77.73, d5, None),  # 5
        (82.307, 0.7, 1.8061),
        (6.223, 3.55, None),
        (-28.392, 0.7, 1.6968),
        (64.541, 0.24, None),
        (22.584, 2.09, 1.84666),  # 10
        (-16.043, 1.0, 1.66547),
        (40.111, d12, None),
        (INF, 1.6, None),
        (8.141, 1.72, 1.60602),
        (-72.295, 2.32, None),  # 15
        (30.187, 0.7, 1.71736),
        (6.982, 0.6, None),
        (13.467, 1.58, 1.51823),
        (80.263, d19, None),
        (9.087, 1.7, 1.834),  # 20
        (2324.588, 0.2, None),
        (-308.441, 0.7, 1.84666),
        (8.284, 0.45, None),
        (10.33, 1.82, 1.60602),
        (-122.862, d25, None),  # 25
        (INF, 3.3, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6999241B2/example-3")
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
