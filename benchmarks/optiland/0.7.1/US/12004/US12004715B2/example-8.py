"""Endoscope objective, 10 elements, 1.109 mm, f/3.02, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d12, d15
    1: (0.110913, 0.15, 0.2444, 0.6918),
    2: (0.121923, 0.7358, 0.1052, 0.2452),
}


def rows(d9, d12, d15):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.34, 1.88815),  # 1
        (1.2866, 1.2, None),
        (INF, 0.45, 1.51825),
        (INF, 0.93, None),
        (-9.2138, 1.6, 1.77621),  # 5
        (-2.1791, 0.32, 1.79192),
        (-3.264, 0.02, None),
        (3.0261, 0.717, 1.65222),
        (201.4069, d9, None),
        (2.9154, 0.4, 1.93429),  # 10
        (1.7853, 0.2, None),
        (INF, d12, None),
        (-8.415, 0.3, 1.6734),
        (1.4007, 0.65, 1.53947),
        (-12.4275, d15, None),  # 15
        (2.9859, 1.2, 1.77621),
        (-14.1885, 0.24, None),
        (12.778, 1.5, 1.53947),
        (-1.9349, 0.35, 1.97189),
        (-3.888, 1.12, None),  # 20
        (INF, 0.7, 1.88815),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12004715B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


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
lens = build(table, epd=epd, angle=66.95)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
