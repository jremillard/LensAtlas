"""Zoom lens, 10 elements, 8.24 to 23.47 mm, f/2 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d11, d19, d21
    1: (2.27, 9.35, 5.44, 1.03, 3.456321),
    2: (7.84, 3.78, 3.28, 3.19, 3.456071),
    3: (10.62, 0.99, 1.01, 5.46, 3.461385),
}


def rows(d5, d10, d11, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (92.584, 1.2, 1.834),  # 1
        (19.564, 6.0, 1.51633),
        (-71.69, 0.15, None),
        (38.124, 2.8, 1.7725),
        (-100.187, d5, None),  # 5
        (97.637, 1.0, 1.7725),
        (14.118, 2.0, None),
        (-11.793, 0.8, 1.834),
        (7.468, 2.5, 1.84666),
        (-57.161, d10, None),  # 10
        (INF, d11, None),
        (35.066, 2.0, 1.7725),
        (-25.503, 0.15, None),
        (7.235, 3.0, 1.60311),
        (-57.755, 0.5, None),  # 15
        (-24.601, 3.5, 1.84666),
        (5.936, 2.24, None),
        (13.783, 2.0, 1.834),
        (-20.396, d19, None),
        (INF, 6.45, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4991942A/example-5")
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
