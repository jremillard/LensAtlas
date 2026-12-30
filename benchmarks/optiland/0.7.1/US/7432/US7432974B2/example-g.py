"""Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12
    1: (11.0529, 3.0),
    2: (3.99, 7.7712),
    3: (1.5, 12.5423),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00062411, -8.9699e-07, -2.7168e-08, 5.6463e-09),
    14: (0.0, 0.0013371, -3.085e-05, 1.0398e-09, 1.5028e-07),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (21.905, 1.0, 1.79952),  # 1
        (5.4876, 1.9041, None),
        (133.8501, 0.9, 1.79952),
        (12.643, 0.2, None),
        (7.5698, 1.5775, 1.84666),  # 5
        (19.3947, d6, None),
        (INF, 1.0, None),
        (11.9178, 1.6467, 1.58913),
        (-11.0083, 0.3, None),
        (3.5308, 1.5734, 1.72916),  # 10
        (7.2012, 0.5, 1.80518),
        (2.5388, d12, None),
        (-24.9058, 2.0739, 1.58913),
        (-5.976, 0.5, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.8, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 1.2, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7432974B2/example-g")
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
