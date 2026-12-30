"""Zoom lens, 10 elements, 3.77 to 54.95 mm, f/1.66 to 2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d16, d19
    1: (2.27108, 0.5, 16.74, 7.86, 3.85),
    2: (6.21028, 10.04, 7.2, 4.14, 7.56),
    3: (18.6271, 16.14, 1.1, 8.63, 3.07),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.8004, 0.000313957, 0.0, 0.00010085, 0.0, -3.74248e-06, 0.0, 4.73495e-08, 0.0),
    14: (-31.9258, -3.73458e-05, 0.0, 4.79503e-05, 0.0, -3.1418e-06, 0.0, 4.89477e-08, 0.0),
    17: (2.4968, 0.0, -0.00034572, 0.0, 1.99827e-05, 0.0, -2.02421e-06, 0.0, 6.96083e-08),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (43.129, 0.95, 1.84666),  # 1
        (17.561, 4.52, 1.60311),
        (-1112.865, 0.17, None),
        (18.476, 2.77, 1.83481),
        (71.073, d5, None),  # 5
        (84.205, 0.55, 1.883),
        (6.143, 1.97, None),
        (-13.429, 0.55, 1.804),
        (8.273, 0.83, None),
        (10.689, 1.17, 2.14352),  # 10
        (34.396, d11, None),
        (INF, 0.9, None),
        (7.357, 2.94, 1.58313),
        (-62.985, 0.13, None),
        (7.915, 0.55, 1.84666),  # 15
        (5.743, d16, None),
        (12.872, 2.84, 1.55332),
        (-6.735, 0.5, 1.84666),
        (-11.712, d19, None),
        (INF, 1.86, 1.51633),  # 20
        (INF, 4.06, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8514498B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=33.58)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
