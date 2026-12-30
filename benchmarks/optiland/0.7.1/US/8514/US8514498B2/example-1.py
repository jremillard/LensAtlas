"""Zoom lens, 10 elements, 3.82 to 44.2 mm, f/1.66 to 2.59. Optiland 0.7.1.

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
    1: (2.3012, 0.5, 15.74, 6.55, 3.54),
    2: (6.06699, 9.43, 6.81, 3.48, 6.6),
    3: (17.0656, 15.14, 1.1, 6.59, 3.49),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.59514, 0.000275629, 0.0, 9.42978e-05, 0.0, -4.41243e-06, 0.0, 6.41615e-08, 0.0),
    14: (-96.2756, -3.00943e-05, 0.0, 3.69027e-05, 0.0, -3.82587e-06, 0.0, 7.15431e-08, 0.0),
    17: (0.385078, 0.0, -0.000260194, 0.0, 2.39315e-05, 0.0, -2.4222e-06, 0.0, 9.16438e-08),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (66.001, 0.95, 1.84666),  # 1
        (18.685, 4.7, 1.63854),
        (-114.064, 0.17, None),
        (17.467, 2.55, 1.83481),
        (57.96, d5, None),  # 5
        (56.26, 0.55, 1.883),
        (6.522, 1.78, None),
        (-13.053, 0.55, 1.7725),
        (7.582, 0.86, None),
        (9.936, 1.28, 1.94595),  # 10
        (39.954, d11, None),
        (INF, 0.9, None),
        (7.121, 3.02, 1.58313),
        (-61.804, 0.13, None),
        (7.812, 0.55, 1.84666),  # 15
        (5.584, d16, None),
        (12.076, 2.8, 1.55332),
        (-6.753, 0.5, 1.84666),
        (-11.481, d19, None),
        (INF, 1.86, 1.51633),  # 20
        (INF, 4.07, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8514498B2/example-1")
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
lens = build(table, epd=epd, angle=33.23)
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
