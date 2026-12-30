"""Projection lens, 14 elements, 141.96 to 173.19 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d29, d30
    1: (68.12, 0.0, 352.8234),
    2: (55.62, 26.78, 352.8128),
    3: (45.37, 53.56, 352.8113),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (2.554, 7.65e-08, -2.919e-11, 9.951e-15, -7.035e-19, -1.578e-22),
    29: (-0.3734, 2.91e-08, -3.501e-12, 3.573e-15, -7.709e-19, 5.46e-23),
}  # fmt: skip


def rows(d12, d29, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (201.69, 6.8, 1.62299),  # 1
        (79.92, 15.24, None),
        (171.74, 14.53, 1.51633),
        (-934.47, 0.4, None),
        (126.47, 5.1, 1.60311),  # 5
        (62.81, 49.35, None),
        (83.12, 3.6, 1.7725),
        (66.06, 14.23, None),
        (-90.81, 3.5, 1.7725),
        (827.34, 0.2, None),  # 10
        (166.18, 9.76, 1.6727),
        (-156.38, d12, None),
        (INF, 1.0, None),
        (765.37, 9.72, 1.51823),
        (-161.69, 9.37, None),  # 15
        (-84.25, 4.4, 1.7725),
        (-125.28, 13.05, None),
        (249.53, 13.53, 1.51823),
        (-165.04, 37.33, None),
        (-194.33, 4.6, 1.7725),  # 20
        (162.9, 2.57, None),
        (156.16, 14.04, 1.497),
        (-189.05, 0.2, None),
        (-3750.64, 4.7, 1.834),
        (220.84, 1.07, None),  # 25
        (275.71, 11.76, 1.497),
        (-200.72, 0.2, None),
        (-1000.88, 10.31, 1.48749),
        (-150.0, d29, None),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781349A/example-3")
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
