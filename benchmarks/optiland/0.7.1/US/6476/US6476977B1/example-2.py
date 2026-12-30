"""Zoom lens for video cameras, 11 elements, 3.6 to 80.96 mm, f/1.65 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d13, d18, d24
    1: (0.7, 20.34, 9.65, 3.094401),
    2: (12.07, 8.98, 4.81, 7.927999),
    3: (19.34, 1.71, 11.19, 1.51631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-5.05661, 0.00105132, -3.01859e-05, 8.62996e-07, -1.06064e-08),
    16: (-3.21159, 0.000300621, -1.04283e-05, 5.07044e-07, -8.77225e-09),
}  # fmt: skip


def rows(d5, d13, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (43.27, 1.1, 1.84666),  # 1
        (20.378, 4.8, 1.696797),
        (1106.334, 0.15, None),
        (20.679, 2.6, 1.772499),
        (51.393, d5, None),  # 5
        (19.78, 0.7, 1.882997),
        (4.567, 2.81, None),
        (-14.203, 0.6, 1.834807),
        (24.982, 0.2, None),
        (8.742, 2.6, 1.84666),  # 10
        (-13.932, 0.23, None),
        (-9.428, 0.6, 1.804),
        (23.567, d13, None),
        (INF, 0.7, None),
        (8.168, 3.72, 1.583126),  # 15
        (-23.701, 0.15, None),
        (11.589, 0.7, 1.84666),
        (7.067, d18, None),
        (12.208, 3.0, 1.51633),
        (-6.973, 0.6, 1.805181),  # 20
        (-12.592, 2.71, None),
        (INF, 4.0, 1.51633),
        (INF, 0.0, None),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476977B1/example-2")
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
