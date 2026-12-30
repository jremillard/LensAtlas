"""Zoom lens, 12 elements, 103 to 289.79 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d20
    1: (3.0, 45.13, 44.72, 50.47232),
    2: (17.96, 18.44, 45.75, 61.130429),
    3: (21.58, 4.5, 46.14, 71.092036),
}


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (84.196, 7.84, 1.51633),  # 1
        (-185.956, 0.2, None),
        (87.664, 7.57, 1.48749),
        (-138.657, 2.0, 1.80518),
        (620.418, d5, None),  # 5
        (284.917, 5.64, 1.80518),
        (-43.889, 1.5, 1.6968),
        (47.88, 4.88, None),
        (-45.106, 1.5, 1.7725),
        (203.517, d10, None),  # 10
        (60.579, 5.07, 1.60311),
        (-124.527, 0.2, None),
        (43.029, 6.37, 1.48749),
        (-73.674, 2.1, 1.80518),
        (280.501, d15, None),  # 15
        (43.422, 3.15, 1.56732),
        (-867.177, 1.61, None),
        (-36.61, 1.5, 1.834),
        (24.326, 5.11, 1.80518),
        (-1355.819, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5347399A/example-4")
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
