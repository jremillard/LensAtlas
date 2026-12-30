"""Zoom lens, 7 elements, 4.1 to 23.7 mm, f/2.52 to 6.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62698, 16.99, 1.74, 2.48, 3.77),
    2: (2.77916, 4.31, 5.82, 6.64, 3.1),
    3: (3.52155, 0.5, 12.81, 10.09, 0.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.87561e-05, -8.26858e-06, 1.28195e-07, -6.35e-10),
    2: (-0.762, 0.000384815, -1.0652e-05, -9.12385e-08, 0.0),
    3: (0.0, 0.000412216, 0.0, 0.0, 0.0),
    4: (0.0, -5.82024e-05, 1.30871e-06, -4.04389e-07, 1.02861e-08),
    6: (-0.395, 0.000207144, -7.90379e-06, 5.78208e-07, 0.0),
    9: (-0.674, -0.000757817, 5.60996e-05, 0.0, 0.0),
    10: (0.0, -0.000140025, 3.26707e-05, 7.86476e-07, 0.0),
    12: (0.0, 0.000627334, -1.10246e-05, 0.0, 0.0),
    14: (0.0, 0.000938294, -1.85385e-05, 4.66428e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-40.985, 0.45, 1.7432),  # 1
        (5.175, 1.3, None),
        (11.586, 2.0, 1.63493),
        (389.892, d4, None),
        (INF, 0.1, None),  # 5
        (4.755, 1.99, 1.7432),
        (54.818, 0.35, 1.68893),
        (4.194, 0.47, None),
        (6.642, 1.9, 1.497),
        (-13.548, d10, None),  # 10
        (13.288, 0.5, 1.53071),
        (6.628, d12, None),
        (-41.749, 1.8, 1.53071),
        (-6.757, d14, None),
        (INF, 0.3, 1.51633),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8427758B2/example-5")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=49.255)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
