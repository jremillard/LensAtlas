"""Endoscope objective, 11 elements, 1.084 mm, f/3.42, two focus positions. Optiland 0.7.1.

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
    1: (0.108401, 0.15, 0.3435, 0.5685),
    2: (0.117611, 0.57, 0.256, 0.236),
}


def rows(d9, d12, d15):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.34, 1.88815),  # 1
        (1.3383, 1.078, None),
        (6.044, 0.45, 1.48915),
        (2.0791, 0.843, None),
        (14.182, 1.6, 1.77621),  # 5
        (-1.6879, 0.32, 1.58482),
        (-4.5957, 0.02, None),
        (4.0754, 0.717, 1.59667),
        (-8.6881, d9, None),
        (-19.9927, 0.4, 1.85504),  # 10
        (6.0323, 0.2, None),
        (INF, d12, None),
        (7.0194, 0.3, 1.64268),
        (1.2018, 0.65, 1.49846),
        (4.6383, d15, None),  # 15
        (3.0725, 0.8, 1.77621),
        (-6.843, 0.241, None),
        (10.9631, 1.5, 1.53947),
        (-2.0587, 0.35, 1.97189),
        (-5.006, 0.116, None),  # 20
        (INF, 0.5, 1.51825),
        (INF, 0.8, None),
        (INF, 0.55, 1.88815),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12004715B2/example-6")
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
lens = build(table, epd=epd, angle=65.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
