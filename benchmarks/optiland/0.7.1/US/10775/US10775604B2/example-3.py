"""Endoscope objective, 6 elements, 1.028 mm, f/6.178, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d4, d6
    1: (0.102762, 0.16, 0.7),
    2: (0.102884, 0.49, 0.37),
}


def rows(d4, d6):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (0.8359, 0.55, None),
        (-2.339, 0.42, 1.883),
        (-5.702, d4, None),
        (1.354, 0.46, 1.58913),  # 5
        (1.581, d6, None),
        (INF, 0.03, None),
        (INF, 0.15, None),
        (2.8343, 1.15, 1.7725),
        (-3.2936, 1.35, None),  # 10
        (2.439, 1.1, 1.48749),
        (-1.322, 0.52, 1.95906),
        (-3.071, 0.09, None),
        (INF, 0.8, 1.521),
        (INF, 0.7435, None),  # 15
        (INF, 0.7, 1.51633),
        (INF, 0.01, 1.513),
        (INF, 0.5, 1.61062),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10775604B2/example-3")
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
lens = build(table, epd=epd, angle=69.94)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=67.28)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))
