"""Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d21
    1: (1.0, 21.927, 15.138, 4.178, 2.0, 1.289921),
    2: (10.862, 12.065, 7.434, 10.022, 3.861, 1.289828),
    3: (19.927, 3.0, 1.5, 12.418, 7.399, 1.289728),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -5.3935e-05, 4.1946e-08, -9.5303e-10, 1.0291e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (56.3926, 4.5069, 1.6968),  # 1
        (INF, d2, None),
        (61.3654, 1.6283, 1.60311),
        (16.844, 4.4851, None),
        (-118.1919, 1.382, 1.51633),  # 5
        (14.0448, 5.9891, None),
        (18.2335, 3.0078, 1.84666),
        (25.3491, d8, None),
        (INF, d9, None),
        (28.4847, 4.727, 1.72916),  # 10
        (-18.6604, 0.1186, None),
        (-17.0347, 0.9, 1.84666),
        (-75.5981, d13, None),
        (114.218, 3.4652, 1.56384),
        (-19.3116, d15, None),  # 15
        (INF, 21.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.0, 1.51),
        (INF, 1.0, None),
        (INF, 0.8, 1.523),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6016228A/example-7")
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
