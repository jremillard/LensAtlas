"""Zoom lens, 9 elements, 2.64 to 6.14 mm, f/1.23 to 1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19
    1: (2.14634, 15.76, 4.53, 2.18, 1.103342),
    2: (2.96622, 6.9, 2.33, 4.38, 1.107166),
    3: (3.35519, 4.35, 0.13, 6.58, 1.108253),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-0.655588, 8.07646e-05, 4.93643e-06, -1.50086e-07, 3.21825e-09, 9.00619e-22),
    10: (28.9983, 0.000293716, 7.328e-06, -2.53707e-07, 6.12086e-09, 0.0),
    16: (0.0, 0.000297811, 6.6572e-07, -1.50538e-07, 5.97715e-09, 0.0),
    17: (0.0, 0.000729586, 5.07932e-06, -3.26314e-07, 2.16244e-08, 0.0),
}  # fmt: skip


def rows(d7, d8, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (22.984, 0.9, 2.001),  # 1
        (7.082, 6.36, None),
        (-20.976, 0.6, 1.6968),
        (44.586, 0.9, None),
        (29.567, 0.7, 1.7725),  # 5
        (13.3, 2.26, 1.94595),
        (64.812, d7, None),
        (INF, d8, None),
        (9.377, 3.2, 1.55332),
        (51.911, 0.15, None),  # 10
        (10.382, 3.08, 1.497),
        (-27.191, 0.15, None),
        (10.542, 2.62, 1.497),
        (-70.63, 0.6, 1.84666),
        (5.744, 1.37, None),  # 15
        (7.394, 2.52, 1.76802),
        (77.541, d17, None),
        (INF, 2.0, 1.52),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9350919B2/embodiment-1")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
lens = build(table, epd=epd, angle=70.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
