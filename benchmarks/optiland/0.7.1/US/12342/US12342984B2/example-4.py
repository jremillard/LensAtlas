"""Endoscope objective, 6 elements, 1.425 to 1.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.071  # no value depends on it

POSITIONS = {  # object distance, d2, d11
    1: (60.0, 0.40331, 0.22167),
    2: (30.0, 0.12596, 0.49902),
}


def rows(d2, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.3, 1.77066),  # 1
        (INF, d2, None),
        (6.2715, 0.3, 1.65222),
        (0.7359, 0.31, None),
        (5.2249, 1.0933, 1.97189),  # 5
        (126.9299, 0.0444, None),
        (INF, 0.0, None),
        (INF, 0.4, 1.523),
        (INF, 0.1403, None),
        (-2.7559, 0.3665, 1.88815),  # 10
        (-1.2847, d11, None),
        (3.2689, 1.0924, 1.65425),
        (-2.0523, 0.3066, 1.93429),
        (-14.7929, 0.08, None),
        (4.5632, 0.6, 1.59143),  # 15
        (INF, 0.8, 1.51825),
        (INF, 1.3, 1.51825),
        (INF, 0.02, 1.5119),
        (INF, 0.4, 1.6135),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12342984B2/example-4")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
