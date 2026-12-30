"""Zoom lens, 6 elements, 7.81 to 23.4 mm, f/2.7 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (16.84, 7.61, 4.39, 1.000941),
    2: (5.83, 16.91, 3.71, 1.011522),
    3: (2.04, 27.2, 2.04, 1.024225),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.98991, 0.00118431, -8.37667e-06, 1.06596e-07),
    6: (-0.280267, -3.83945e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (52.542, 1.5, 1.6779),  # 1
        (5.272, 1.82, None),
        (8.506, 2.2, 1.69895),
        (20.392, d4, None),
        (INF, 0.8, None),  # 5
        (5.699, 2.6, 1.8061),
        (33.105, 0.6, 1.80518),
        (4.957, 0.9, None),
        (17.71, 1.8, 1.6516),
        (-20.404, d10, None),  # 10
        (13.49, 1.8, 1.48749),
        (165.216, d12, None),
        (INF, 2.5, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943962B2/example-3")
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
