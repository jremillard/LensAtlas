"""Zoom lens, 9 elements, 3.12 to 7.93 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (17.12, 0.96, 7.002391),
    2: (8.26, 8.6, 6.996634),
    3: (2.64, 20.81, 7.000649),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (31.42, 1.0, 1.755),  # 1
        (11.64, 4.67, None),
        (162.05, 1.0, 1.755),
        (15.07, d4, None),
        (-250.26, 2.26, 1.84666),  # 5
        (-18.7, 2.34, None),
        (-7.62, 1.82, 1.834),
        (47.63, 0.4, None),
        (3407.97, 4.23, 1.755),
        (-12.52, 0.1, None),  # 10
        (54.92, 4.33, 1.62041),
        (-15.13, d12, None),
        (INF, 4.83, None),
        (-13.07, 0.8, 1.84666),
        (15.69, 0.65, None),  # 15
        (22.48, 2.68, 1.816),
        (-13.7, 0.1, None),
        (12.93, 3.61, 1.755),
        (-294.01, 0.0, None),
        (INF, 5.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6396642B2/embodiment-2")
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
