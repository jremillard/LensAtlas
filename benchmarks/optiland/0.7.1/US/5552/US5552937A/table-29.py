"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.56 mm, f/2.083 to 3.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (14.195, 1.6, 1.810973),
    2: (4.104, 6.009, 1.809512),
    3: (2.54, 7.962, 1.807092),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0003633, -2.708e-06, 1.001e-07, -1.263e-09),
    8: (0.0, -0.0008826, 2.301e-05, -8.04e-06, 2.076e-07),
    9: (0.0, -0.0001189, 3.012e-05, -9.532e-06, 3.42e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (43.546, 1.5, 1.66793),  # 1
        (5.559, 1.51, None),
        (15.138, 0.8, 1.7725),
        (4.861, 1.33, None),
        (6.467, 1.7, 1.80518),  # 5
        (12.339, d6, None),
        (INF, 1.0, None),
        (6.337, 2.4, 1.60602),
        (-14.789, 0.1, None),
        (10.162, 2.0, 1.58913),  # 10
        (-10.162, 0.82, 1.68649),
        (4.271, 0.46, None),
        (11.401, 1.6, 1.51823),
        (-11.401, d14, None),
        (INF, 4.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552937A/table-29")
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
