"""Zoom lens, 10 elements, 5.1 to 48.86 mm, f/3.33 to 6.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16
    1: (0.3, 17.01, 5.89, 2.71),
    2: (9.38, 8.48, 15.58, 2.4),
    3: (18.91, 1.9, 20.81, 3.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.03539e-05, -9.5734e-09, -1.81668e-11, 5.24064e-14, 0.0),
    4: (0.0, -0.000461876, 8.74262e-06, -5.44739e-08, -2.04947e-10, 4.54485e-12),
    5: (0.0, -0.000583876, -1.71899e-05, 1.28991e-06, -7.68821e-08, 1.14268e-09),
    8: (0.0, -0.000278935, -8.14486e-07, -3.16386e-07, 2.10119e-08, -5.58487e-10),
    10: (0.0, 8.47519e-05, -3.87995e-06, 8.96763e-06, -8.51231e-07, 5.42333e-08),
    11: (0.0, 0.00113953, 1.31784e-05, 1.20834e-05, -8.57713e-07, 7.70524e-08),
    17: (0.0, -0.000675878, 3.47904e-05, -3.62323e-06, 6.43945e-08, 0.0),
    18: (0.0, 0.00133179, -0.000105913, 8.70045e-08, 3.74188e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (22.769, 1.0, 1.92286),  # 1
        (18.083, 3.9, 1.59201),
        (-101.321, d3, None),
        (-56120.752, 0.8, 1.85135),
        (5.378, 3.1, None),  # 5
        (-39.786, 1.72, 1.94595),
        (-11.667, 0.7, 1.864),
        (-34.361, d8, None),
        (INF, 0.0, None),
        (5.346, 2.64, 1.58313),  # 10
        (-36.165, 0.1, None),
        (7.526, 1.8, 1.497),
        (-6.17, 0.44, 1.60342),
        (4.042, d14, None),
        (19.114, 2.62, 1.497),  # 15
        (-17.759, d16, None),
        (46.247, 1.2, 1.497),
        (-40.056, 0.3, None),
        (INF, 0.4, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907349B2/example-2")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
