"""Zoom lens, 6 elements, 24.7 to 58.5 mm, f/4.1 to 9.6. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12
    1: (7.86, 5.662305),
    2: (3.94, 17.930604),
    3: (1.36, 37.049672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.00017687, -0.00048835, -9.083e-06, -5.4387e-07, -2.2684e-08, 0.0),
    8: (0.0023831, -9.9755e-05, -3.4756e-06, -2.7334e-07, -8.4197e-09, 0.0),
    9: (-0.0079755, 0.00021168, 5.5528e-06, -3.0588e-08, -2.7413e-09, 3.9712e-11),
    10: (-0.00092311, 1.7117e-05, 3.0219e-06, -5.194e-08, -4.4301e-10, -9.4458e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (21.072, 1.5, 1.67003),  # 1
        (37.909, 1.8, None),
        (-14.205, 0.7, 1.84666),
        (-31.218, 2.6, None),
        (59.608, 2.0, 1.62299),  # 5
        (-18.658, 0.5, None),
        (-11.855, 1.4, 1.58913),
        (-7.575, d8, None),
        (-23.787, 2.0, 1.492),
        (-20.949, 4.24, None),  # 10
        (-7.253, 1.1, 1.72916),
        (-21.69, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933284A/example-4")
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
