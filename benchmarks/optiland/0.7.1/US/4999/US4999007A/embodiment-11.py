"""Zoom lens, 5 elements, 9 to 18 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d2, d4, d5, d9, d11
    1: (3.21429, 31.844, 0.8, 7.189, 1.035, 14.708724),
    2: (4.82143, 13.903, 7.953, 4.508, 1.375, 17.048952),
    3: (6.42857, 2.512, 16.314, 1.092, 1.668, 20.17306),
}


def rows(d2, d4, d5, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (57.2354, 1.0, 1.6968),  # 1
        (14.9589, d2, None),
        (21.1928, 1.8046, 1.7495),
        (127.9619, d4, None),
        (INF, d5, None),  # 5
        (19.4199, 1.5, 1.7725),
        (-21.6105, 0.8, None),
        (-10.0482, 1.0, 1.7847),
        (17.8599, d9, None),
        (65.5202, 2.1872, 1.7859),  # 10
        (-10.293, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US4999007A/embodiment-11")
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
lens = build(table, epd=epd, angle=25.0)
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
