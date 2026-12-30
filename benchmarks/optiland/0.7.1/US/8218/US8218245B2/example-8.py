"""Zoom lens, 16 elements, 14.28 to 180 mm, f/3.65 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d6, d16, d22, d29
    1: (3.91233, 0.1, 21.48, 8.9, 0.56),
    2: (5.79739, 9.71, 11.98, 3.55, 16.05),
    3: (9.7093, 27.16, 7.46, 1.48, 31.84),
    4: (16.9021, 47.52, 4.7, 0.64, 40.24),
    5: (30.5603, 59.98, 1.1, 0.1, 50.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-61.336, 4.39741e-05, -1.88765e-07, 6.33712e-10, -1.12638e-12),
    23: (0.026, -1.19607e-05, -3.2058e-08, -3.16624e-10, 8.98739e-12),
    24: (-249.337, -2.013e-05, -3.24072e-07, 2.27139e-09, 1.47374e-12),
    29: (-127.935, 5.54887e-05, 7.74653e-07, -3.35567e-09, 3.33225e-11),
}  # fmt: skip


def rows(d6, d16, d22, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (75.928, 1.55, 1.85026),  # 1
        (53.25, 0.15, None),
        (52.545, 8.0, 1.43875),
        (-593.994, 0.15, None),
        (61.008, 4.3, 1.497),  # 5
        (195.019, d6, None),
        (62.48, 0.08, 1.5194),
        (68.588, 1.4, 1.883),
        (13.115, 6.2, None),
        (-43.456, 1.2, 1.59201),  # 10
        (17.953, 0.17, None),
        (18.433, 4.5, 1.68893),
        (-75.648, 3.18, None),
        (-20.745, 1.3, 1.6968),
        (21.925, 2.75, 1.801),  # 15
        (-147.418, d16, None),
        (INF, 1.41, None),
        (32.197, 3.4, 1.497),
        (-48.659, 0.15, None),
        (24.688, 5.1, 1.58267),  # 20
        (-22.064, 1.0, 1.8061),
        (33.231, d22, None),
        (16.483, 3.8, 1.497),
        (138.428, 0.15, None),
        (52.558, 2.4, 1.51633),  # 25
        (-86.807, 0.15, None),
        (-126.753, 1.1, 1.79952),
        (16.842, 4.9, 1.51633),
        (-80.871, d29, None),
        (INF, 4.57, 1.51633),  # 30
        (INF, 31.02, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8218245B2/example-8")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
lens = build(table, epd=epd, angle=39.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
