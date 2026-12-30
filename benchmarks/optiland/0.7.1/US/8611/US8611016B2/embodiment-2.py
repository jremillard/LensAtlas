"""Zoom lens, 14 elements, 18.5399 to 87.3004 mm, f/3.60532 to 5.76901. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d4, d10, d19, d23, d25
    1: (5.14237, 1.2101, 24.4044, 3.1, 16.5086, 14.950955),
    2: (7.80988, 14.5172, 11.0972, 7.5654, 12.0435, 14.950631),
    3: (15.1326, 24.6148, 1.0, 13.0748, 6.5339, 14.950708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.69282e-06, -6.45222e-10, -7.2584e-13, 1.66047e-15),
    7: (0.0, 1.13469e-05, -1.45516e-08, 0.0, 0.0),
    15: (0.0, 5.67011e-05, 1.26088e-07, 0.0, 0.0),
    17: (0.0, -2.30451e-05, 6.87297e-08, 0.0, 0.0),
    25: (0.0, 2.52997e-05, -2.1708e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (40.5539, 1.2, 1.84666),  # 1
        (25.4897, 7.8281, 1.72916),
        (-1060.1452, 0.1316, 1.5134),
        (-518.5896, d4, None),
        (-129.0751, 0.9, 1.91082),  # 5
        (13.7823, 3.4332, None),
        (-26.1371, 1.2, 1.694),
        (30.867, 0.15, None),
        (24.8393, 2.1546, 1.94595),
        (2103.4699, d10, None),  # 10
        (14.4211, 2.9081, 1.6727),
        (58.1343, 0.2374, None),
        (18.9318, 0.6, 1.90366),
        (8.9748, 3.8344, 1.525),
        (486.0632, 1.6173, None),  # 15
        (INF, 3.5, None),
        (25.8268, 2.9673, 1.5067),
        (-14.816, 0.5, 1.80518),
        (-22.7077, d19, None),
        (28.9446, 0.6, 1.83481),  # 20
        (11.7335, 1.6106, None),
        (-32.9469, 0.6, 1.618),
        (94.7919, d23, None),
        (21.501, 6.4232, 1.525),
        (-53.4424, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8611016B2/embodiment-2")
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
lens = build(table, epd=epd, angle=33.5303)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=14.7707)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=6.7396)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
