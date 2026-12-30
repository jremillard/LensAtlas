"""Zoom lens, 13 elements, 1 to 9.52 mm, f/1.66 to 2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22
    1: (0.14, 1.42, 1.72, 0.53, 0.3930114),
    2: (2.28, 0.34, 1.08, 1.17, 0.3886573),
    3: (2.69, 0.14, 1.86, 0.39, 0.3630928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-5.94087, -0.764728, 1.15668, 0.987489, -11.5001, -33.7181),
    12: (-5.97879, 0.0466179, -0.00448768, -0.00124657, -0.00275809, 0.0),
    13: (-2.19001, -0.0101764, 0.0189549, 0.00568239, -0.0101019, 0.0),
    17: (-3.43739, 0.0407514, -0.0222021, 0.0682069, 0.148043, -0.0922867),
}  # fmt: skip


def rows(d5, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (6.938, 0.23, 1.84666),  # 1
        (3.633, 1.26, 1.51633),
        (-16.603, 0.03, None),
        (2.893, 0.78, 1.696797),
        (7.514, d5, None),  # 5
        (5.442, 0.12, 1.882997),
        (0.753, 0.41, None),
        (-1.0, 0.14, 1.66532),
        (1.125, 0.42, 1.84666),
        (-8.116, d10, None),  # 10
        (INF, 0.17, None),
        (1.88, 0.75, 1.583126),
        (-2.087, 0.03, None),
        (5.484, 0.43, 1.712995),
        (-3.443, 0.12, 1.84666),  # 15
        (3.676, d16, None),
        (1.912, 0.49, 1.51633),
        (-6.717, d18, None),
        (INF, 0.38, 1.5168),
        (INF, 0.15, 1.55232),  # 20
        (INF, 0.18, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6674580B2/example-2")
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
