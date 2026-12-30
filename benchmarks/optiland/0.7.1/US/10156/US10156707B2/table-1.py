"""Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.82 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d14, d16, d20
    1: (1.21219, 0.4, 9.94216, 4.9844, 2.64064, 0.419848),
    2: (1.74707, 1.99608, 5.13205, 9.29684, 2.89064, 0.419748),
    3: (2.90706, 7.53964, 2.83585, 11.57322, 3.8161, 0.419734),
    4: (5.1135, 12.05887, 0.59009, 14.20962, 3.56545, 0.419913),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.29719e-05, 3.61922e-08, 0.0, 0.0),
    6: (0.0, -0.0021588, 3.12591e-05, 1.07858e-05, -3.73219e-07),
    7: (0.0, -0.00241357, 0.000154254, 4.62223e-07, 0.0),
    11: (0.0, -0.000532252, 0.0, 0.0, 0.0),
    12: (0.0, 0.00334168, -0.0001128, 0.0, 0.0),
    14: (4.5071, -0.0031512, -0.000267555, -9.7394e-05, 0.0),
    15: (0.0, 8.84897e-05, 8.14627e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (15.1335, 0.4, 1.84666),  # 1
        (10.8229, 2.4, 1.62263),
        (-181.0268, d3, None),
        (-74.4862, 0.3, 1.83481),
        (4.8217, 1.85, None),  # 5
        (-38.6322, 0.7, 1.53113),
        (8.2801, 0.1, None),
        (7.4753, 1.05, 1.94595),
        (17.5, d9, None),
        (INF, 0.2, None),  # 10
        (3.8315, 2.0, 1.58913),
        (-8.3456, 0.2, None),
        (357.208, 1.1, 1.63494),
        (4.7701, d14, None),
        (25.4371, 1.3, 1.53113),  # 15
        (-39.4019, d16, None),
        (INF, 0.21, 1.5168),
        (INF, 0.39, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10156707B2/table-1")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.0921)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
