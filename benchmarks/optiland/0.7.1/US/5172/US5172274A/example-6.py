"""Camera lens, 9 elements, 100 mm, f/1.4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d17
    1: (INF, 21.1, 44.057273),
    2: (976.25, 9.95, 55.207273),
}


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (59.318, 10.33, 1.757),  # 1
        (142.77, 0.23, None),
        (77.863, 6.05, 1.6935),
        (150.243, 0.48, None),
        (49.552, 6.08, 1.6935),  # 5
        (65.025, 6.11, None),
        (152.087, 2.33, 1.7847),
        (33.363, d8, None),
        (71.275, 5.66, 1.7725),
        (11461.308, 6.94, None),  # 10
        (-50.13, 4.55, 1.6727),
        (82.006, 4.52, None),
        (-92.026, 2.33, 1.6727),
        (55.236, 11.45, 1.834),
        (-52.841, 0.12, None),  # 15
        (95.443, 4.74, 1.8061),
        (-785.494, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5172274A/example-6")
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
