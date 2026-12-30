"""Zoom lens, 8 elements, 36 to 68 mm, f/4.78 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (22.093, 25.009407),
    2: (11.605, 32.637691),
    3: (3.996, 43.091384),
}


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (226.548, 1.5, 1.7725),  # 1
        (19.43, 4.74, None),
        (22.868, 3.0, 1.78472),
        (37.88, d4, None),
        (INF, 1.0, None),  # 5
        (43.097, 2.82, 1.48749),
        (-21.905, 1.5, 1.84666),
        (-32.902, 0.2, None),
        (12.276, 3.56, 1.51633),
        (-129.692, 1.58, None),  # 10
        (-33.207, 1.75, 1.834),
        (22.511, 3.01, None),
        (54.595, 4.67, 1.61293),
        (-18.841, 7.6, None),
        (-9.526, 1.5, 1.7725),  # 15
        (-23.224, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5339195A/example-1")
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
