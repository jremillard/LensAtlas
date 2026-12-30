"""Zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21, d25
    1: (1.7005, 0.45, 5.07, 4.512, 3.282, 2.809, 0.576066),
    2: (2.42437, 2.385, 3.135, 2.463, 3.333, 4.807, 0.560579),
    3: (3.47602, 4.141, 1.379, 0.5, 3.018, 7.085, 0.590139),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000179454, -4.5363e-06, 5.85513e-07, -2.46516e-08, 4.01958e-10),
    6: (0.0, -6.34659e-06, -5.68418e-06, 1.19784e-06, -6.70188e-08, 1.3468e-09),
    13: (0.0, -0.00015957, 3.28915e-05, -1.19704e-05, 1.29497e-06, 0.0),
    15: (0.0, -0.000429528, -5.87287e-06, 3.90181e-06, -4.27847e-07, 0.0),
    20: (0.0, 0.000345535, 7.80149e-05, -1.23397e-05, 1.51306e-06, 0.0),
    21: (0.0, 0.000338841, 0.000119397, -2.88552e-05, 3.14864e-06, 0.0),
    22: (0.0, -0.00298757, 0.000295357, -2.68969e-05, 1.6383e-06, -3.59111e-08),
    23: (0.0, -0.0056803, 0.000481696, -4.11415e-05, 2.32371e-06, -4.76451e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.6, 1.94595),  # 1
        (17.45, 1.08, None),
        (INF, 7.24, 1.84666),
        (INF, 0.2, None),
        (11.212, 2.4, 1.80139),  # 5
        (-19.301, d6, None),
        (-19.93, 0.5, 1.90366),
        (9.774, 0.92, None),
        (-24.206, 0.5, 1.72916),
        (5.522, 1.16, 1.94595),  # 10
        (14.45, d11, None),
        (INF, 0.94, None),
        (10.943, 0.9, 1.80892),
        (25.943, d14, None),
        (8.62, 1.18, 1.58313),  # 15
        (-95.693, 1.24, None),
        (12.19, 0.55, 1.90366),
        (4.705, 2.1, 1.497),
        (-10.199, d19, None),
        (10.665, 0.95, 1.607),  # 20
        (4.834, d21, None),
        (10.946, 1.54, 1.53048),
        (12.692, 2.82, None),
        (INF, 1.1, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8405914B2/example-2")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
lens = build(table, epd=epd, angle=29.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
