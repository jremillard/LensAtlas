"""Zoom lens, 13 elements, 3.63 to 240 mm, f/2.87 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22, d25, d27
    1: (0.5, 27.68, 17.41, 1.63, 2.76, 9.16, 1.003771),
    2: (19.82, 9.14, 2.5, 2.09, 7.08, 19.36, 0.998864),
    3: (76.77, 0.98, 0.03, 14.83, 28.23, 4.63, 1.024765),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (3175.93, 1.23111e-05, 3.78879e-08, -8.77141e-11, 0.0),
    7: (-0.000883033, -1.34925e-05, -3.39607e-07, -5.98988e-09, 0.0),
    13: (-0.295489, -7.85697e-05, -6.47947e-07, -1.51573e-08, 2.62605e-10),
    14: (-148.533, -9.95689e-06, -7.51143e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (109.862, 0.5, 1.883),  # 1
        (49.564, 6.7, 1.59282),
        (-1412.227, 0.18, None),
        (45.784, 4.0, 1.43875),
        (223.283, d5, None),  # 5
        (685.261, 0.5, 1.883),
        (8.346, 5.69, None),
        (-43.814, 0.5, 1.7725),
        (28.099, 0.2, None),
        (17.969, 2.4, 2.00178),  # 10
        (77.754, d11, None),
        (INF, d12, None),
        (9.226, 3.0, 1.55332),
        (-94.279, 1.25, None),
        (40.039, 0.5, 1.64769),  # 15
        (10.107, 0.4, None),
        (12.963, 0.5, 1.804),
        (7.37, 3.45, 1.48749),
        (-25.998, 0.3, None),
        (INF, d20, None),  # 20
        (48.687, 0.5, 1.48749),
        (16.141, d22, None),
        (21.359, 2.05, 1.7859),
        (-48.9, 0.5, 1.94595),
        (-407.414, d25, None),  # 25
        (INF, 0.8, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8792182B2/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
