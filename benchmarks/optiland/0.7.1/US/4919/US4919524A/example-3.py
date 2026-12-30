"""Copying zoom lens, -2 to -0.5 times, 8 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (250.585, 5.235, 2.352, 1.829, 5.758, 534.562),
    2: (392.57, 0.527, 7.06, 7.06, 0.527, 392.57),
    3: (534.562, 5.758, 1.829, 2.352, 5.235, 250.585),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-90.069, 3.432, 1.51742),  # 1
        (-8485.042, d2, None),
        (82.275, 16.183, 1.72),
        (-122.347, 4.427, None),
        (-100.046, 6.427, 1.62004),  # 5
        (70.439, 5.344, None),
        (303.804, 3.698, 1.6485),
        (-114.741, d8, None),
        (INF, d9, None),
        (114.741, 3.698, 1.6485),  # 10
        (-303.804, 5.344, None),
        (-70.439, 6.427, 1.62004),
        (100.046, 4.427, None),
        (122.347, 16.183, 1.72),
        (-82.275, d15, None),  # 15
        (8485.042, 3.432, 1.51742),
        (90.069, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4919524A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
