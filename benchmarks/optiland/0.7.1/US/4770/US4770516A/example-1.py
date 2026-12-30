"""Camera lens, 9 elements, 100.18 mm, f/2.8. Optiland 0.7.1.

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
    2: (143.4, 48.587),
}


def rows(d11):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (64.764, 4.3, 1.7859),  # 1
        (473.491, 4.773, None),
        (31.18, 4.8, 1.8061),
        (75.635, 1.8, None),
        (152.788, 1.5, 1.80518),  # 5
        (25.817, 11.674, None),
        (-24.386, 1.8, 1.74),
        (-83.74, 4.5, 1.8061),
        (-32.411, 0.15, None),
        (250.715, 4.602, 1.72),  # 10
        (-54.589, d11, None),
        (-906.318, 3.701, 1.80518),
        (-67.189, 5.356, None),
        (-51.897, 1.5, 1.8061),
        (47.12, 10.398, None),  # 15
        (50.044, 5.428, 1.51633),
        (-466.238, 45.515621, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770516A/example-1")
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
