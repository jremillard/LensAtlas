"""Zoom lens for a projector, telecentric to the panel, 6 elements, 79 to 111 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d12, d13
    1: (48.36519, 21.86202, 5.67984, 35.159, 230.9954),
    2: (47.13912, 15.19551, 19.84944, 28.882, 230.6218),
    3: (46.18199, 9.6876, 32.62555, 22.5709, 230.3374),
    4: (45.51662, 5.01754, 44.25388, 16.278, 230.125),
    5: (45.1738, 1.00717, 54.88509, 10.0, 229.9732),
}


def rows(d4, d6, d12, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-280.591, 3.4521, 1.608957),  # 1
        (-54.6077, 0.1, None),
        (101.5751, 3.3972, 1.551048),
        (-160.6879, d4, None),
        (140.4359, 3.0, 1.663367),  # 5
        (64.318, d6, None),
        (-23.3781, 10.0, 1.755201),
        (216.9698, 2.8086, None),
        (-86.6894, 5.633, 1.715273),
        (-36.9573, 0.1, None),  # 10
        (188.4999, 10.4429, 1.665465),
        (-42.4311, d12, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7130131B2/embodiment-1")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
print(json.dumps(out))
