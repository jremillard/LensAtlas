"""Zoom lens, 11 elements, 5.5 to 52.42 mm, f/2.88 to 4.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d24, d26
    1: (1.37, 7.41, 9.08, 6.29, 5.5, 0.495486),
    2: (4.41, 1.08, 7.0, 12.82, 7.37, 0.498111),
    3: (18.2, 1.31, 0.52, 23.4, 3.05, 0.490969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (13.7463, 0.00031682, -3.27593e-06, 1.36507e-08, 9.33347e-10, -1.60821e-11),
    15: (1.2461, -0.00028643, -1.26083e-06, -1.15832e-07, 1.34362e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (30.191, 1.3, 1.805181),  # 1
        (20.205, 4.1, 1.496999),
        (259.345, 0.15, None),
        (21.276, 2.75, 1.603112),
        (78.535, d5, None),  # 5
        (-38.339, 0.65, 1.882997),
        (6.774, 2.6, None),
        (INF, 8.8, 2.0033),
        (INF, 0.09, None),
        (-313577.572, 0.55, 1.696797),  # 10
        (17.444, 0.39, None),
        (15.058, 1.25, 1.92286),
        (49.91, d13, None),
        (INF, d14, None),
        (10.461, 2.5, 1.693501),  # 15
        (-49.586, 3.12, None),
        (16.304, 0.55, 1.92286),
        (8.102, 1.15, None),
        (44.623, 1.2, 1.603112),
        (-43.22, d20, None),  # 20
        (14.688, 3.25, 1.603112),
        (-17.248, 0.3, None),
        (-16.503, 0.55, 1.92286),
        (-28.734, d24, None),
        (INF, 2.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7688519B2/example-3")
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
