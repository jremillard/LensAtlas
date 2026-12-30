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
    1: (244.484, 9.882, 2.997, 1.956, 10.923, 525.851),
    2: (385.167, 0.515, 12.364, 12.364, 0.515, 385.167),
    3: (525.851, 10.923, 1.956, 2.997, 9.882, 244.484),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-109.468, 3.194, 1.51742),  # 1
        (-363.763, d2, None),
        (87.854, 15.214, 1.7859),
        (-147.053, 2.91, None),
        (-122.331, 9.561, 1.62004),  # 5
        (66.659, 3.829, None),
        (212.096, 3.503, 1.6485),
        (-284.721, d8, None),
        (INF, d9, None),
        (284.721, 3.503, 1.6485),  # 10
        (-212.096, 3.829, None),
        (-66.659, 9.561, 1.62004),
        (122.331, 2.91, None),
        (147.053, 15.214, 1.7859),
        (-87.854, d15, None),  # 15
        (363.763, 3.194, 1.51742),
        (109.468, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4919524A/example-2")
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
