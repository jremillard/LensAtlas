"""Zoom lens, 9 elements, 1 to 3 mm, f/2.74 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d19
    1: (2.88, 0.76, 0.63, 0.210691),
    2: (1.16, 2.18, 0.45, 0.203524),
    3: (0.44, 3.26, 0.61, 0.204976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.119329, -0.110868, -0.153042, 0.0164718, -0.983342),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (4.93, 0.44, 1.603112),  # 1
        (-52.251, 0.04, None),
        (4.31, 0.15, 1.712995),
        (1.641, 0.5, None),
        (-7.359, 0.15, 1.743997),  # 5
        (1.494, 0.31, None),
        (1.793, 0.33, 1.84666),
        (3.652, d8, None),
        (INF, 0.13, None),
        (0.792, 0.4, 1.8061),  # 10
        (2.392, 0.09, 1.84666),
        (0.673, 0.16, None),
        (2.182, 0.25, 1.804),
        (-5.89, d14, None),
        (14.95, 0.3, 1.772499),  # 15
        (-2.034, 0.09, 1.84666),
        (-4.27, d17, None),
        (INF, 0.55, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844986B2/embodiment-5")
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
