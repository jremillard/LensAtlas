"""Zoom lens, 19 elements, 102.79 to 389.03 mm, f/4.63 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d10, d15, d16, d19, d26, d34
    1: (22.2009, 4.0, 30.8, 1.6, 8.54, 22.58, 12.3, 64.93),
    2: (39.2868, 55.51, 23.46, 3.74, 21.82, 14.5, 7.79, 69.44),
    3: (66.3874, 76.0, 1.18, 17.22, 37.7, 7.42, 1.2, 76.02),
}


def rows(d5, d10, d15, d16, d19, d26, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (124.836, 7.2, 1.48749),  # 1
        (1676.693, 0.98, None),
        (120.004, 3.5, 1.65412),
        (61.568, 10.94, 1.497),
        (544.957, d5, None),  # 5
        (431.883, 1.6, 1.7725),
        (60.657, 4.14, None),
        (-69.337, 1.6, 1.6968),
        (69.337, 3.45, 1.84666),
        (-39825.716, d10, None),  # 10
        (144.059, 5.43, 1.43387),
        (-58.691, 0.15, None),
        (86.387, 5.4, 1.51742),
        (-63.789, 1.6, 2.001),
        (-230.312, d15, None),  # 15
        (INF, d16, None),
        (-48.183, 1.4, 1.60342),
        (48.183, 3.96, 1.78472),
        (-272.606, d19, None),
        (-190.803, 2.96, 1.7725),  # 20
        (-54.451, 0.15, None),
        (55.678, 5.76, 1.48749),
        (-46.398, 1.4, 1.84666),
        (-285.08, 0.15, None),
        (56.546, 2.91, 1.6968),  # 25
        (227.154, d26, None),
        (85.447, 1.1, 1.7725),
        (24.359, 3.47, None),
        (-78.06, 2.46, 1.80518),
        (-33.722, 1.28, None),  # 30
        (-32.129, 1.1, 1.7725),
        (94.043, 6.5, None),
        (56.876, 4.39, 1.6134),
        (-131.603, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9465203B2/table-1")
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
lens = build(table, epd=epd, angle=11.89)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=6.17)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.18)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
