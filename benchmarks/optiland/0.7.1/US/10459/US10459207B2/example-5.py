"""Zoom lens, 18 elements, 103 to 388 mm, f/4.84 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19

POSITIONS = {  # entrance pupil diameter, d5, d13, d18, d22, d30
    1: (21.281, 17.898, 34.045, 6.078, 20.042, 70.952038),
    2: (37.7358, 41.055, 20.108, 21.988, 8.963, 80.054237),
    3: (66.2116, 58.209, 2.0, 29.609, 8.026, 91.474649),
}


def rows(d5, d13, d18, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (257.902, 2.0, 1.90265),  # 1
        (97.659, 11.0, 1.49782),
        (-314.68, 0.1, None),
        (79.13, 10.0, 1.49782),
        (2088.342, d5, None),  # 5
        (123.691, 5.763, 1.8061),
        (-77.164, 2.0, 1.603),
        (69.162, 5.674, None),
        (-187.746, 2.0, 1.83481),
        (35.095, 4.37, 1.84666),  # 10
        (112.202, 6.514, None),
        (-44.561, 1.8, 1.83481),
        (581.099, d13, None),
        (97.574, 4.25, 1.62041),
        (-88.827, 0.1, None),  # 15
        (84.452, 2.0, 1.90366),
        (32.485, 5.655, 1.62041),
        (-240.662, d18, None),
        (INF, 3.0, None),
        (-57.65, 1.5, 1.71999),  # 20
        (62.52, 3.298, 1.83481),
        (-209.983, d22, None),
        (91.072, 5.0, 1.48749),
        (-99.387, 2.087, None),
        (62.24, 2.0, 1.85026),  # 25
        (35.334, 5.183, 1.49782),
        (602.097, 17.041, None),
        (42.594, 4.263, 1.7552),
        (-76.745, 1.5, 1.883),
        (33.248, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10459207B2/example-5")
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
lens = build(table, epd=epd, angle=11.7)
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
print(json.dumps(out))
