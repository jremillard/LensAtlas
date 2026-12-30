"""Zoom lens, 6 elements, 7.51 to 21.62 mm, f/3.82 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (17.61, 2.97, 8.27),
    2: (7.9, 5.53, 12.95),
    3: (2.54, 5.19, 20.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.96784e-05, 1.88177e-05, -6.94583e-07, 8.21071e-09),
    2: (1.014, 0.000362106, -3.16045e-05, 8.37338e-07, -5.03458e-09),
    3: (0.0, 3.52517e-05, 1.98363e-05, -8.69684e-07, 1.24506e-08),
    5: (-1.669, 0.00163669, 1.85525e-05, -5.86746e-07, 4.17552e-08),
    8: (0.817, 0.00229412, 0.000147421, 1.37442e-06, 2.88869e-07),
    10: (0.0, 0.000155155, 1.10296e-05, -1.02387e-06, 3.11979e-08),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-14.202, 0.7, 1.90366),  # 1
        (11.602, 2.06, 1.94595),
        (100.0, d3, None),
        (INF, -0.4, None),
        (4.895, 2.0, 1.8061),  # 5
        (6.312, 0.7, 1.84666),
        (3.493, 2.0, 1.58313),
        (7.286, 0.74, None),
        (INF, d9, None),
        (16.641, 1.44, 1.497),  # 10
        (-17.351, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.42, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646547B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
print(json.dumps(out))
