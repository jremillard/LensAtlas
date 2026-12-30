"""Zoom lens, 11 elements, 4.42 to 132 mm, f/2.87 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d20, d22, d24
    1: (0.78, 33.41, 10.41, 2.0, 4.72, 9.09, 0.488875),
    2: (6.57, 22.4, 5.12, 3.67, 5.84, 10.6, 0.49294),
    3: (30.23, 8.31, 3.39, 5.89, 4.59, 18.55, 0.491403),
    4: (56.61, 1.73, 1.35, 9.81, 17.0, 9.64, 0.476675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0787705, -2.08842e-05, -6.77575e-08, 5.93737e-09, -3.42438e-10),
    13: (0.661411, -0.000147276, -9.84917e-07, -2.08424e-08, 0.0),
    14: (-10.0023, 6.40118e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (122.347, 1.6, 1.8061),  # 1
        (49.639, 4.89, 1.497),
        (-177.205, 0.18, None),
        (42.896, 3.0, 1.60311),
        (138.111, d5, None),  # 5
        (93.418, 1.0, 1.84862),
        (7.704, 5.02, None),
        (-30.312, 0.7, 1.7725),
        (36.11, 0.3, None),
        (18.112, 2.0, 1.94595),  # 10
        (95.392, d11, None),
        (INF, d12, None),
        (10.384, 2.91, 1.58313),
        (-93.636, 3.16, None),
        (29.195, 0.7, 1.84666),  # 15
        (9.894, 0.45, None),
        (17.618, 1.81, 1.48749),
        (-19.844, d18, None),
        (367.114, 0.7, 1.48749),
        (22.067, d20, None),  # 20
        (17.549, 1.65, 1.48749),
        (-2151.908, d22, None),
        (INF, 0.8, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8331034B2/embodiment-4")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
