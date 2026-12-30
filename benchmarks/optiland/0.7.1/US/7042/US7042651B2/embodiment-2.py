"""Zoom lens, 7 elements, 3.33 to 9.19 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (6.1, 0.8, 1.76, 0.4923586),
    2: (3.26, 1.79, 3.61, 0.4691233),
    3: (0.8, 6.1, 1.76, 0.4514259),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0047602, -0.00023258, 1.1012e-05),
    4: (0.0, -9.8689e-05, -0.00010096, -3.0657e-06),
    6: (0.0, -0.0016343, -0.00018322, -2.1419e-05),
    10: (0.0, 0.010861, 0.0012415, 0.00040454),
    12: (0.0, 0.0018531, -0.00052742, 5.4633e-05),
    14: (0.0, 0.00095703, 1.8578e-05, -2.2208e-06),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-5.21, 0.5, 1.5891),  # 1
        (3.51, 0.74, None),
        (6.94, 0.92, 1.7552),
        (101.6, d4, None),
        (INF, 0.0, None),  # 5
        (3.21, 1.17, 1.6204),
        (-11.33, 0.1, None),
        (6.85, 0.93, 1.6204),
        (-6.16, 0.5, 1.7215),
        (3.88, d10, None),  # 10
        (-19.73, 0.5, 1.4875),
        (8.04, d12, None),
        (8.57, 1.24, 1.6385),
        (-7.6, 0.1, None),
        (INF, 1.44, 1.5477),  # 15
        (INF, 0.8, None),
        (INF, 0.6, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-2")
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
