"""Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.1 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.2443, 10.108903),
    2: (2.6998, 44.974869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00014457, -7.1581e-07, -2.0078e-08, 3.4199e-10, -3.4421e-12),
    3: (0.0, 5.9045e-05, -1.8217e-07, 1.5978e-08, -4.798e-10, 3.8659e-12),
    8: (0.0, 7.0915e-05, -5.6919e-07, 4.1662e-08, -7.3427e-10, 5.0883e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (29.5317, 2.46, 1.7847),  # 1
        (15.7988, 2.72, None),
        (16.4352, 1.88, 1.6727),
        (16.229, 0.95, None),
        (59.8158, 3.13, 1.58913),  # 5
        (-12.0428, 1.0, None),
        (INF, d7, None),
        (-31.2352, 3.29, 1.58423),
        (-20.1611, 4.3, None),
        (-10.4354, 1.88, 1.83481),  # 10
        (-30.6227, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5654830A/example-2")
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
print(json.dumps(out))
