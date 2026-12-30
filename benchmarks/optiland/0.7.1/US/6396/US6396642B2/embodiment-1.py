"""Zoom lens, 9 elements, 3.08 to 7.84 mm, f/1.36 to 1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.15  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (19.12, 1.2, 4.766237),
    2: (9.18, 5.43, 4.76614),
    3: (2.95, 12.18, 4.764808),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (39.35, 1.07, 1.62041),  # 1
        (11.08, 4.46, None),
        (63.39, 1.01, 1.7432),
        (11.69, d4, None),
        (34.72, 3.07, 1.84666),  # 5
        (-20.86, 3.43, None),
        (-8.79, 0.78, 1.84666),
        (72.37, 0.27, None),
        (443020.91, 3.79, 1.7432),
        (-12.03, 0.13, None),  # 10
        (88.03, 3.67, 1.8061),
        (-16.79, d12, None),
        (INF, 2.21, None),
        (-7.78, 2.14, 1.84666),
        (19.4, 0.22, None),  # 15
        (33.85, 3.6, 1.7432),
        (-9.51, 0.09, None),
        (12.27, 2.79, 1.7432),
        (-42.03, 0.0, None),
        (INF, 5.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6396642B2/embodiment-1")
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
