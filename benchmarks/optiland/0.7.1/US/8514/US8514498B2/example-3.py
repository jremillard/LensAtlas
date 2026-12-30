"""Zoom lens, 10 elements, 3.82 to 44.24 mm, f/1.66 to 2.64. Optiland 0.7.1.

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
    1: (2.3012, 0.5, 15.74, 6.68, 3.56),
    2: (6.01914, 9.43, 6.81, 3.63, 6.61),
    3: (16.7576, 15.14, 1.1, 6.8, 3.44),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.59521, 0.0002906, 0.0, 9.5473e-05, 0.0, -4.48927e-06, 0.0, 6.51546e-08, 0.0),
    14: (-96.07, -7.17152e-06, 0.0, 3.72875e-05, 0.0, -3.93169e-06, 0.0, 7.41615e-08, 0.0),
    17: (0.147662, 0.0, -0.000227188, 0.0, 2.28843e-05, 0.0, -2.26984e-06, 0.0, 8.48915e-08),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (64.618, 0.95, 1.84666),  # 1
        (18.65, 4.7, 1.63854),
        (-116.689, 0.17, None),
        (17.405, 2.55, 1.83481),
        (57.484, d5, None),  # 5
        (122.438, 0.55, 1.883),
        (6.21, 1.91, None),
        (-14.456, 0.55, 1.7725),
        (8.26, 0.81, None),
        (10.327, 1.56, 1.94595),  # 10
        (52.16, d11, None),
        (INF, 0.9, None),
        (7.14, 2.99, 1.58313),
        (-62.269, 0.13, None),
        (7.847, 0.55, 1.84666),  # 15
        (5.6, d16, None),
        (12.179, 2.93, 1.55332),
        (-6.735, 0.5, 1.84666),
        (-11.586, d19, None),
        (INF, 1.86, 1.51633),  # 20
        (INF, 4.06, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8514498B2/example-3")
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
lens = build(table, epd=epd, angle=33.25)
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
