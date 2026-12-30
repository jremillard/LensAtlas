"""Zoom lens, 11 elements, 100 to 190.97 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d20
    1: (96.316, 121.00095),
    2: (44.285, 146.808433),
    3: (5.264, 183.763186),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (122.527, 22.76, 1.60311),  # 1
        (834.331, 1.94, None),
        (428.8, 4.16, 1.6968),
        (63.108, 18.36, None),
        (513.233, 4.16, 1.713142),  # 5
        (93.41, 18.72, None),
        (92.28, 10.83, 1.69895),
        (184.992, d8, None),
        (104.729, 19.71, 1.62041),
        (-124.514, 3.7, 1.62004),  # 10
        (-503.795, 6.94, None),
        (57.902, 14.1, 1.5168),
        (249.004, 7.42, None),
        (-241.908, 9.37, 1.80518),
        (-184.314, 2.78, 1.72825),  # 15
        (56.464, 8.78, None),
        (-199.298, 8.66, 1.62588),
        (-78.755, 0.28, None),
        (103.43, 7.96, 1.62588),
        (295.655, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4169660A/embodiment-14")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
