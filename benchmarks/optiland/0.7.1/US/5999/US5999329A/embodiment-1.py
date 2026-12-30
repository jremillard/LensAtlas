"""Zoom lens, 6 elements, 6.15 to 17.5 mm, f/3.96 to 7.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (1.55303, 8.6312, 1.0, 2.8946),
    2: (2.07254, 3.6397, 1.4073, 7.4786),
    3: (2.45787, 1.35, 2.0515, 9.1243),
}


def rows(d2, d7, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-148.3404, 0.8, 1.65426),  # 1
        (5.8096, d2, None),
        (12.731, 1.1, 1.70559),
        (-10.6839, 0.1, None),
        (3.4331, 1.3, 1.48914),  # 5
        (26.6951, 0.3, None),
        (INF, d7, None),
        (-8.7256, 0.8, 1.85504),
        (3.2042, 1.187, None),
        (-104.3257, 1.3, 1.56605),  # 10
        (-4.7525, d11, None),
        (-2289.1909, 1.984, 1.63003),
        (-7.4666, 0.5, None),
        (INF, 3.05, 1.51872),
        (INF, 1.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5999329A/embodiment-1")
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
    return value(lens.paraxial.f2())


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
lens = build(table, epd=epd, angle=26.855)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
