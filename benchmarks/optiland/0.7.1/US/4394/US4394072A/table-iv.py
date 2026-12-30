"""Zoom lens, 10 elements, 80.017 to 200.044 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d11, d18
    1: (2.538, 17.752, 34.988, 76.56),
    2: (31.234, 4.0, 20.043, 76.56),
    3: (45.463, 8.315, 1.5, 76.56),
}


def rows(d6, d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (82.993, 3.5, 1.785),  # 1
        (53.332, 0.506, None),
        (52.534, 8.0, 1.517),
        (-689.814, 0.35, None),
        (127.303, 4.0, 1.517),  # 5
        (296.8, d6, None),
        (-136.062, 1.5, 1.517),
        (72.268, d8, None),
        (-110.011, 1.5, 1.72),
        (25.693, 4.0, 1.762),  # 10
        (108.283, d11, None),
        (32.691, 8.0, 1.531),
        (-24.326, 1.5, 1.785),
        (-116.54, 13.483, None),
        (161.822, 5.446, 1.785),  # 15
        (-42.92, 9.919, None),
        (-23.606, 1.5, 1.785),
        (-81.128, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394072A/table-iv")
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
