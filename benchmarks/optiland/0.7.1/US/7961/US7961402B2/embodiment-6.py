"""Zoom lens, 20 elements, 25.68 to 340.96 mm, f/3.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d6, d14, d20, d23, d30, d36
    1: (7.33714, 2.0, 34.121, 2.185, 8.092, 3.042, 39.012004),
    2: (19.978, 48.676, 12.526, 5.629, 4.648, 8.222, 55.479843),
    3: (58.7862, 82.082, 2.0, 8.103, 2.174, 1.6, 73.257249),
}


def rows(d6, d14, d20, d23, d30, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (189.894, 2.5, 1.834),  # 1
        (72.94, 0.0, None),
        (72.94, 10.2, 1.43775),
        (-406.625, 0.15, None),
        (70.308, 8.5, 1.60311),  # 5
        (573.023, d6, None),
        (37.658, 1.3, 1.834),
        (20.99, 6.68, None),
        (202.948, 1.3, 1.8061),
        (18.409, 4.86, 1.78472),  # 10
        (62.423, 5.06, None),
        (-24.503, 1.1, 1.7725),
        (45.211, 2.91, 1.80518),
        (-88.641, d14, None),
        (INF, 1.0, None),  # 15
        (34.144, 3.49, 1.62041),
        (-74.9, 0.1, None),
        (47.719, 4.09, 1.48749),
        (-28.748, 1.1, 1.80518),
        (-107.421, d20, None),  # 20
        (-35.28, 1.2, 1.713),
        (20.846, 2.7, 1.78472),
        (61.066, d23, None),
        (269.415, 3.92, 1.48749),
        (-24.422, 0.12, None),  # 25
        (71.902, 2.84, 1.618),
        (-91.6, 0.75, None),
        (29.644, 5.22, 1.497),
        (-25.09, 1.2, 1.8061),
        (110.292, d30, None),  # 30
        (-165.614, 1.2, 1.8061),
        (38.079, 3.19, None),
        (-322.381, 1.2, 1.7725),
        (32.457, 0.1, None),
        (29.793, 3.39, 1.74077),  # 35
        (-89.105, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7961402B2/embodiment-6")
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
lens = build(table, epd=epd, angle=30.3)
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
