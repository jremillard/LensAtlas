"""Zoom lens, 10 elements, 5.086 to 58.890 mm, f/3.251 to 6.300. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d11, d17, d19
    1: (0.3, 15.63, 3.139, 4.542),
    2: (8.86, 7.39, 13.84, 3.894),
    3: (19.305, 2.493, 16.991, 4.542),
    4: (20.143, 1.796, 17.739, 3.879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.34805e-06, -2.36501e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.000121192, -2.12253e-05, 2.33239e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00179232, -2.61352e-05, 6.28232e-07, 0.0, 0.0),
    8: (0.0, -0.00216063, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.000497586, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -0.000396232, -1.62403e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    14: (0.0, 0.000381327, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    18: (0.0, 1.0064e-05, -8.5746e-07, 0.0, 0.0, 0.0),
    19: (0.0, -3.00176e-05, -2.64213e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d17, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (19.8964, 0.9, 1.94595),  # 1
        (16.5301, 3.8, 1.59201),
        (-1470.7525, d3, None),
        (89.7363, 0.8, 1.883),
        (6.4923, 3.0472, None),  # 5
        (3533.2262, 0.7, 1.77377),
        (6.4369, 0.2, None),
        (6.5171, 0.85, 1.72151),
        (12.7331, 0.3, None),
        (9.7949, 1.79, 1.92286),  # 10
        (18.3686, d11, None),
        (INF, -0.1, None),
        (5.9399, 3.32, 1.59201),
        (-16.8713, 0.14, None),
        (6.5405, 1.88, 1.497),  # 15
        (-8.479, 0.39, 1.61293),
        (3.6221, d17, None),
        (126339.7743, 2.72, 1.53071),
        (-10.9935, d19, None),
        (INF, 0.3, 1.51633),  # 20
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.41, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8284496B2/lens-table-8")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
