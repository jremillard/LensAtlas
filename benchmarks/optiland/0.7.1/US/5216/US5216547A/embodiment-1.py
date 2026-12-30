"""Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (3.773, 8.347, 10.518717),
    2: (7.585, 4.536, 20.165174),
    3: (10.719, 1.401, 33.01157),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.3408e-05, -5.9855e-07, 1.029e-08),
    12: (0.0, -9.8303e-05, 9.8303e-08, -4.2943e-09),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (12.948, 1.2, 1.80518),  # 1
        (10.48, 3.5, 1.48749),
        (27.442, d3, None),
        (INF, 2.1, None),
        (-8.512, 1.0, 1.8061),  # 5
        (-13.168, 1.02, None),
        (-30.613, 1.7, 1.51602),
        (-11.883, 0.2, None),
        (-298.542, 2.08, 1.56873),
        (-16.389, d10, None),  # 10
        (-24.543, 2.4, 1.5005),
        (-19.851, 1.98, None),
        (-12.267, 1.7, 1.603),
        (622.82, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5216547A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
