"""Zoom lens, 16 elements, 71.773 to 291.963 mm, f/4.59 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d5, d10, d15, d23, d28
    1: (15.6368, 1.65, 28.9039, 20.3493, 13.6315, 52.59213),
    2: (25.0168, 30.4176, 15.7723, 14.9521, 9.766, 77.133409),
    3: (50.4254, 65.7475, 3.615, 7.8202, 1.5, 98.396758),
}


def rows(d5, d10, d15, d23, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (75.0392, 5.6833, 1.48749),  # 1
        (617.3294, 0.2, None),
        (88.8879, 1.4, 1.7859),
        (44.0278, 8.0931, 1.497),
        (526.7875, d5, None),  # 5
        (275.584, 1.0, 1.7725),
        (32.9367, 2.9002, None),
        (-251.0357, 1.0, 1.48749),
        (25.3841, 4.0675, 1.6727),
        (135.9493, d10, None),  # 10
        (INF, 2.0, None),
        (29.8854, 5.0241, 1.48749),
        (-268.4437, 2.0014, None),
        (-34.6079, 1.0, 1.7725),
        (-94.7884, d15, None),  # 15
        (-29.8468, 2.7103, 1.72825),
        (-23.8487, 0.1, None),
        (70.8448, 1.0, 1.8061),
        (28.8852, 8.2977, 1.48749),
        (-20.2504, 1.0, 1.8061),  # 20
        (-42.2605, 0.1, None),
        (37.757, 3.5, 1.7725),
        (199.3442, d23, None),
        (97.6915, 1.0, 1.62041),
        (26.3176, 2.9258, None),  # 25
        (-153.4459, 2.5953, 1.84666),
        (-40.0547, 1.2, 1.7725),
        (200.0, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8049968B2/embodiment-3")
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
lens = build(table, epd=epd, angle=16.412)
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
