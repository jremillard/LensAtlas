"""Zoom lens, 20 elements, 25.7 to 340.03 mm, f/3.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d22, d29, d35
    1: (7.34286, 2.1, 33.17, 2.247, 7.885, 1.5, 45.908875),
    2: (20.4082, 51.019, 12.89, 4.934, 5.199, 7.902, 59.786682),
    3: (58.6259, 80.638, 2.0, 7.818, 2.315, 7.876, 70.698577),
}


def rows(d5, d13, d19, d22, d29, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (171.091, 2.8, 1.834),  # 1
        (71.027, 10.168, 1.43875),
        (-484.257, 0.15, None),
        (69.258, 8.5, 1.58),
        (597.496, d5, None),  # 5
        (38.302, 1.3, 1.84922),
        (20.733, 7.72, None),
        (201.247, 1.3, 1.80797),
        (16.2, 6.01, 1.78472),
        (62.149, 4.057, None),  # 10
        (-22.871, 1.1, 1.77482),
        (47.198, 2.929, 1.80518),
        (-91.298, d13, None),
        (INF, 1.0, None),
        (34.399, 3.823, 1.62088),  # 15
        (-70.934, 0.1, None),
        (48.537, 4.371, 1.49309),
        (-29.641, 1.1, 1.80518),
        (-100.204, d19, None),
        (-35.014, 1.2, 1.71778),  # 20
        (22.992, 2.523, 1.80518),
        (55.474, d22, None),
        (221.055, 4.213, 1.48749),
        (-24.9, 0.1, None),
        (70.726, 2.994, 1.618),  # 25
        (-95.494, 0.1, None),
        (28.93, 5.658, 1.497),
        (-26.709, 1.2, 1.79577),
        (108.263, d29, None),
        (-157.099, 1.2, 1.81287),  # 30
        (36.935, 1.848, None),
        (-308.629, 1.2, 1.7725),
        (32.76, 0.1, None),
        (29.507, 4.312, 1.74077),
        (-87.532, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7961402B2/embodiment-4")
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
