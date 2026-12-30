"""Endoscope objective, 10 elements, 1.124 mm, f/3.48, two focus positions. Optiland 0.7.1.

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
    1: (0.112398, 0.15, 0.3002, 0.7108),
    2: (0.124764, 0.6298, 0.2621, 0.2691),
}


def rows(d9, d12, d15):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.34, 1.88815),  # 1
        (1.3136, 1.173, None),
        (INF, 0.45, 1.51825),
        (INF, 1.04, None),
        (-22.0438, 1.6, 1.77621),  # 5
        (-1.9707, 0.32, 1.58482),
        (-5.4934, 0.02, None),
        (3.1357, 0.717, 1.59667),
        (-11.8675, d9, None),
        (-29.3373, 0.4, 1.85504),  # 10
        (5.4879, 0.1, None),
        (INF, d12, None),
        (146.8933, 0.3, 1.6734),
        (1.2019, 0.65, 1.53947),
        (27.7287, d15, None),  # 15
        (3.1252, 1.2, 1.77621),
        (-11.8652, 0.241, None),
        (11.7363, 1.5, 1.53947),
        (-2.0431, 0.35, 1.97189),
        (-4.0454, 0.124, None),  # 20
        (INF, 0.35, 1.51825),
        (INF, 0.934, None),
        (INF, 0.8, 1.88815),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12004715B2/example-7")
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
lens = build(table, epd=epd, angle=65.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
