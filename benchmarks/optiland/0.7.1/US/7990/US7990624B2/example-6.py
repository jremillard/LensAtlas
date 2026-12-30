"""Zoom lens, 14 elements, 5.12 to 97.98 mm, f/2.87 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d24, d27, d29
    1: (0.7, 24.03, 8.72, 4.18, 7.61, 0.997658),
    2: (20.61, 7.55, 4.68, 3.24, 14.18, 0.993667),
    3: (39.9, 1.13, 2.03, 27.3, 5.93, 0.984315),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.604956, -6.13122e-05, 7.43105e-07, -6.93878e-08, 2.12024e-09),
    16: (-1.57825, -1.1707e-05, 2.31644e-07, -9.19245e-10, 0.0),
    25: (0.0570981, -2.84712e-06, 3.2863e-07, -6.43908e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d24, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (72.147, 1.8, 1.8061),  # 1
        (35.11, 6.3, 1.497),
        (-1895.867, 0.2, None),
        (35.096, 4.2, 1.60311),
        (174.495, d5, None),  # 5
        (52.397, 1.0, 1.883),
        (11.15, 2.1, None),
        (30.45, 0.8, 1.883),
        (9.11, 3.6, None),
        (-26.688, 0.7, 1.8061),  # 10
        (79.207, 0.2, None),
        (20.565, 2.3, 1.92286),
        (-94.03, d13, None),
        (INF, d14, None),
        (10.132, 3.2, 1.58313),  # 15
        (-57.516, 3.01, None),
        (26.728, 0.8, 1.8061),
        (10.549, 0.5, None),
        (19.583, 0.7, 2.0033),
        (7.632, 2.7, 1.71999),  # 20
        (-36.695, 0.5, None),
        (-271.272, 0.7, 1.58313),
        (56.38, 0.3, None),
        (INF, d24, None),
        (20.173, 2.4, 1.7725),  # 25
        (-23.872, 0.6, 1.834),
        (124.132, d27, None),
        (INF, 1.0, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7990624B2/example-6")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
