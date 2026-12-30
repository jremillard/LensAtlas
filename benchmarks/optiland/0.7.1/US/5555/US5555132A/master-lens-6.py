"""Zoom lens, 10 elements, 4.7 to 46.8 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (0.8, 13.54, 5.71, 2.01, 3.88336),
    2: (13.36, 0.98, 4.6, 3.12, 2.807862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.914068, -8.76743e-05, -6.30037e-07, 8.86838e-08, -3.26086e-09),
    13: (-0.860167, 0.000120432, -2.0171e-06, 8.72027e-08, -3.17966e-09),
    18: (-1.19338, 0.0002424495, 1.10516e-06, 1.5174e-07, -5.90709e-09),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (41.099, 0.9, 1.805177),  # 1
        (18.52, 5.1, 1.58913),
        (-62.45, 0.12, None),
        (14.908, 2.7, 1.603112),
        (38.64, d5, None),  # 5
        (38.64, 0.6, 1.772499),
        (5.694, 2.13, None),
        (-6.668, 0.8, 1.66547),
        (6.668, 1.9, 1.79925),
        (82.608, d10, None),  # 10
        (INF, 1.0, None),
        (7.805, 3.0, 1.60602),
        (-21.52, 1.39, None),
        (18.622, 0.7, 1.84666),
        (8.379, d15, None),  # 15
        (9.2, 0.8, 1.84666),
        (6.12, 2.9, 1.60602),
        (-29.003, d18, None),
        (INF, 4.0, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5555132A/master-lens-6")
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
print(json.dumps(out))
