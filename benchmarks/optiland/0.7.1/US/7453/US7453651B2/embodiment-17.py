"""Zoom lens, 6 elements, 6.38 to 18.19 mm, f/2.85 to 5.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (15.34, 9.26, 0.37, 0.494888),
    2: (6.92, 10.54, 2.82, 0.498727),
    3: (1.85, 12.81, 6.5, 0.515862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000217189, -2.98032e-05, 1.48353e-06, -3.40461e-08, 3.02907e-10),
    2: (0.0, -0.000207586, -4.33996e-05, 5.25203e-07, 3.32246e-08, -1.94333e-09),
    5: (0.0, -0.000528573, -1.33398e-05, 2.7591e-07, 0.0, 0.0),
    6: (0.0, 0.000855888, -1.76624e-05, 6.79592e-07, 0.0, 0.0),
    11: (0.0, -0.00332411, -0.000352006, 4.66226e-05, -2.64394e-06, 3.32286e-08),
    12: (0.0, -0.00356302, -0.000147838, 2.30901e-05, -1.23575e-06, 1.93601e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (50.191, 0.72, 1.8061),  # 1
        (5.444, 2.89, None),
        (10.422, 1.27, 1.94595),
        (16.946, d4, None),
        (7.04, 1.81, 1.5254),  # 5
        (-8.786, 1.69, None),
        (-16.277, 0.62, 2.0033),
        (14.256, 1.22, None),
        (-148.022, 1.28, 1.51742),
        (-5.866, d10, None),  # 10
        (-36.746, 1.12, 1.5247),
        (42.022, d12, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-17")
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
