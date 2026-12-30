"""Zoom lens, 9 elements, 5.12 to 48.09 mm, f/2.74 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d17, d19
    1: (1.86861, 0.8, 24.44, 2.36, 7.09),
    2: (6.05013, 16.28, 5.98, 6.17, 12.54),
    3: (7.79281, 18.12, 2.36, 15.02, 14.37),
    4: (8.5875, 19.15, 1.53, 25.63, 12.6),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-1.10479, 0.000163437, 6.23338e-07),
    12: (0.0, 0.000128365, -9.92006e-07),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (26.795, 4.36, 1.7725),  # 1
        (-108.45, 1.0, 1.84666),
        (127.297, d3, None),
        (96.083, 0.9, 1.883),
        (7.531, 4.44, None),  # 5
        (-18.279, 0.8, 1.7725),
        (39.018, 0.4, None),
        (21.058, 1.81, 1.92286),
        (-187.42, d9, None),
        (INF, 1.1, None),  # 10
        (6.79, 2.69, 1.59201),
        (-28.893, 1.9, None),
        (47.938, 0.7, 1.84666),
        (6.029, 0.62, None),
        (10.442, 1.74, 1.69895),  # 15
        (101.799, 0.6, None),
        (INF, d17, None),
        (17.191, 1.91, 1.48749),
        (-400.0, d19, None),
        (INF, 0.8, 1.49831),  # 20
        (INF, 1.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8649106B2/embodiment-1")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=39.64)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
