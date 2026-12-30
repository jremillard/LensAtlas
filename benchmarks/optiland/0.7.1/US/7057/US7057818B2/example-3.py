"""Zoom lens, 12 elements, 5.7 to 54.95 mm, f/2.88 to 3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d12, d13, d20, d23, d25
    1: (0.8, 22.89, 4.4, 5.88, 2.2, 7.347931),
    2: (18.27, 6.45, 0.868, 4.88, 6.75, 7.340537),
    3: (23.57, 1.82, 1.399, 8.84, 2.25, 7.344538),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.00418198, -2.368e-05, -8.1624e-05, -3.62525e-05, 9.59434e-06, -1.27944e-06, 5.64188e-08, 0.0, -7.69897e-10),
}  # fmt: skip


def rows(d5, d12, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (57.362, 1.2, 1.84666),  # 1
        (28.923, 4.1, 1.48749),
        (-161.49, 0.2, None),
        (25.004, 2.8, 1.772499),
        (73.138, d5, None),  # 5
        (44.14, 0.7, 1.834),
        (6.64, 3.13, None),
        (-18.987, 0.6, 1.806098),
        (32.22, 0.66, None),
        (16.269, 2.5, 1.84666),  # 10
        (-22.26, 0.6, 1.772499),
        (346.847, d12, None),
        (INF, d13, None),
        (9.187, 2.6, 1.583126),
        (-421.284, 2.16, None),  # 15
        (17.477, 0.6, 1.761821),
        (8.326, 0.82, None),
        (63.679, 1.4, 1.48749),
        (-32.982, 1.11, None),
        (INF, d20, None),  # 20
        (16.607, 2.6, 1.696797),
        (-16.607, 0.6, 1.84666),
        (-82.933, d23, None),
        (INF, 2.2, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7057818B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
