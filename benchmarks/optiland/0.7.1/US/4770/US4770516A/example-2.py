"""Camera lens, 9 elements, 100.16 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11
    1: (INF, 2.5),
    2: (146.34, 48.587),
}


def rows(d11):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (64.0, 4.5, 1.7859),  # 1
        (750.15, 3.05, None),
        (31.747, 5.41, 1.8061),
        (66.12, 1.9, None),
        (128.547, 1.5, 1.80518),  # 5
        (26.047, 10.64, None),
        (-25.16, 1.8, 1.74),
        (-120.0, 5.0, 1.8061),
        (-34.0, 0.15, None),
        (244.668, 4.44, 1.72),  # 10
        (-57.0, d11, None),
        (-1351.297, 3.34, 1.80518),
        (-68.597, 4.64, None),
        (-55.555, 1.5, 1.8061),
        (46.035, 11.59, None),  # 15
        (51.387, 5.51, 1.51633),
        (-370.0, 46.9341, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770516A/example-2")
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
