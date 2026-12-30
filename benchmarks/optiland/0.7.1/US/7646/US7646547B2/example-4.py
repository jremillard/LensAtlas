"""Zoom lens, 7 elements, 7.51 to 21.62 mm, f/3.82 to 6. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d12
    1: (17.12, 2.97, 7.11),
    2: (7.62, 6.19, 11.35),
    3: (2.09, 5.25, 19.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.93898e-05, 2.0205e-05, -7.16655e-07, 8.24537e-09),
    3: (0.0, -5.40678e-06, 2.18912e-05, -9.29715e-07, 1.29057e-08),
    5: (-1.753, 0.00161802, 1.30324e-05, -5.37442e-07, 4.61596e-08),
    8: (1.235, 0.00246506, 0.00017441, -6.80292e-06, 1.62237e-06),
    10: (0.0, 0.000152134, 1.19379e-05, -1.21368e-06, 4.06969e-08),
}  # fmt: skip


def rows(d3, d9, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-14.017, 0.7, 1.90366),  # 1
        (11.214, 2.45, 1.94595),
        (120.518, d3, None),
        (INF, -0.4, None),
        (4.995, 2.09, 1.8061),  # 5
        (9.18, 0.91, 1.84666),
        (3.878, 2.0, 1.58313),
        (7.393, 0.74, None),
        (INF, d9, None),
        (14.0, 1.4, 1.497),  # 10
        (-24.036, 1.0, 1.94595),
        (-23.33, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.42, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646547B2/example-4")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
