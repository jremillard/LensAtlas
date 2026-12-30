"""Zoom lens, 6 elements, 8.16 to 23.5 mm, f/2.89 to 5.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4

POSITIONS = {  # entrance pupil diameter, d3, d8, d10, d12
    1: (2.82353, 14.75, 1.1, 2.5, 4.97),
    2: (3.16364, 10.89, 3.82, 2.33, 4.4),
    3: (3.52865, 7.57, 5.84, 3.25, 4.0),
    4: (3.91361, 4.75, 7.63, 5.45, 3.57),
    5: (4.28051, 2.53, 9.42, 7.72, 3.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-16.025, -0.00031131, 1.28912e-05, -2.32621e-07, 1.94746e-09),
    3: (70.098, 2.81845e-05, 1.91821e-07, 5.60745e-08, -2.4883e-09),
    5: (-1.211, 0.000477122, 2.36137e-06, 3.39207e-07, 2.60202e-09),
    6: (0.0, 0.000420224, -3.82318e-06, 0.0, 0.0),
    10: (0.0, 3.32937e-05, 4.4649e-06, -2.08795e-06, 7.95117e-08),
    12: (-9.714, -0.000762805, 1.43896e-05, -6.63909e-08, -7.05542e-10),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-14.89, 0.7, 1.58313),  # 1
        (15.93, 0.68, 1.63494),
        (49.617, d3, None),
        (INF, 0.0, None),
        (4.953, 1.68, 1.6935),  # 5
        (-30.326, 0.2, None),
        (9.435, 1.52, 1.8081),
        (3.555, d8, None),
        (80.0, 0.8, 1.52542),
        (26.236, d10, None),  # 10
        (-82.545, 1.9, 1.7432),
        (-10.496, d12, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.5, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7656590B2/example-8")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
lens = build(table, epd=epd, angle=31.37)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
