"""Zoom lens, 9 elements, 36 to 102 mm, f/3.7 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (16.066, 4.397366),
    2: (8.552, 22.088359),
    3: (1.992, 65.84843),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (27.34, 2.5, 1.62041),  # 1
        (39.977, 2.8, None),
        (-24.269, 8.1, 1.80218),
        (-5000.0, 0.2, None),
        (30.712, 2.5, 1.79631),  # 5
        (11.939, 8.1, 1.6172),
        (-67.221, 0.3, None),
        (43.816, 2.25, 1.5186),
        (-34.679, 1.44, None),
        (INF, 0.6, None),  # 10
        (213.5, 1.2, 1.67003),
        (-200.174, d12, None),
        (-49.391, 3.0, 1.80384),
        (-21.897, 1.5, None),
        (-27.898, 1.2, 1.78797),  # 15
        (-2575.489, 5.8, None),
        (-14.526, 1.2, 1.79631),
        (-32.852, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5229887A/embodiment-4")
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
