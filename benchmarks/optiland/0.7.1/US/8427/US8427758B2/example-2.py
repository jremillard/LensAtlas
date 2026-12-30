"""Zoom lens, 7 elements, 4.08 to 31.3 mm, f/3.21 to 6.67. Optiland 0.7.1.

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
    1: (1.27103, 21.86, 2.7, 1.3, 4.26),
    2: (2.18375, 7.46, 4.71, 8.22, 4.66),
    3: (4.69265, 1.7, 11.03, 16.09, 1.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000254412, -6.0677e-06, 7.485e-08, -4.45e-10),
    2: (-1.247, 4.0885e-05, 2.11073e-05, -3.23402e-07, 0.0),
    3: (0.0, -0.000228624, 0.0, 0.0, 0.0),
    4: (0.0, 1.22707e-05, -1.73667e-05, 4.35113e-07, -4.37631e-09),
    6: (-0.285, 0.000229129, -1.51407e-05, 5.51813e-07, 0.0),
    9: (-0.954, -0.000673859, 3.07853e-05, 0.0, 0.0),
    10: (0.0, 5.18933e-05, 1.77375e-06, 8.82455e-07, 0.0),
    12: (0.0, 0.000460787, 1.14881e-05, 0.0, 0.0),
    14: (0.0, 0.000561312, -9.25884e-06, 1.727e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-39.538, 0.6, 1.7432),  # 1
        (6.071, 1.3, None),
        (9.203, 1.73, 2.00129),
        (14.389, d4, None),
        (INF, 0.1, None),  # 5
        (5.623, 1.56, 1.8061),
        (10.05, 0.4, 1.84666),
        (5.185, 0.44, None),
        (5.868, 2.23, 1.497),
        (-11.739, d10, None),  # 10
        (24.038, 0.6, 1.53071),
        (5.534, d12, None),
        (302.806, 2.25, 1.53071),
        (-7.885, d14, None),
        (INF, 0.3, 1.51633),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8427758B2/example-2")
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
lens = build(table, epd=epd, angle=48.955)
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
