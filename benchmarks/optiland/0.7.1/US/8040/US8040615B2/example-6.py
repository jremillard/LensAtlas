"""Zoom lens, 11 elements, 6.5 to 61 mm, f/3.5 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (0.9, 15.13311, 5.66087, 6.59264, 4.209879),
    2: (10.93565, 5.09746, 2.06239, 10.19112, 4.210085),
    3: (13.96348, 2.06963, 8.7039, 3.54961, 4.210186),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.5496, 6.129e-06, 4.7568e-09, 0.0),
    7: (-0.7504, 0.00036388, 7.0012e-06, -1.3653e-08),
    13: (-0.8329, 0.00015414, 2.2849e-05, -9.8908e-07),
    22: (0.0, -0.00011666, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (25.9678, 1.4, 1.94595),  # 1
        (21.021, 6.1, 1.49782),
        (339.322, 0.1, None),
        (17.2833, 4.7, 1.49782),
        (132.3282, d5, None),  # 5
        (-1236.7392, 1.0, 1.85049),
        (5.0328, 2.2, None),
        (-38.8019, 1.0, 1.883),
        (11.0291, 0.9, None),
        (11.6547, 1.6, 1.94595),  # 10
        (96.0997, d11, None),
        (INF, 0.5, None),
        (4.8302, 1.8, 1.48749),
        (11.7906, 0.1, None),
        (9.025, 1.0, 1.83481),  # 15
        (5.3685, 0.8, None),
        (-83.9696, 1.7, 1.49782),
        (-10.6798, 0.0, None),
        (INF, d19, None),
        (9.844, 1.0, 2.00069),  # 20
        (6.478, 3.5, 1.49782),
        (-21.765, d22, None),
        (INF, 1.6, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8040615B2/example-6")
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
