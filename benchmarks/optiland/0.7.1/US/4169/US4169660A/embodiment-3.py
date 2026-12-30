"""Zoom lens, 10 elements, 100 to 191 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d19
    1: (92.86, 121.259275),
    2: (40.81, 147.101441),
    3: (1.8, 184.105043),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (171.693, 22.8, 1.60323),  # 1
        (-2879.172, 1.9, None),
        (2776.004, 4.2, 1.6779),
        (66.347, 18.9, None),
        (496.166, 4.2, 1.713),  # 5
        (118.458, 15.8, None),
        (94.69, 10.8, 1.59507),
        (227.424, d8, None),
        (202.204, 9.7, 1.62041),
        (-202.204, 2.8, 1.80518),  # 10
        (-400.225, 0.3, None),
        (73.964, 13.6, 1.51118),
        (682.897, 0.3, None),
        (57.583, 12.5, 1.5168),
        (77.7, 10.8, None),  # 15
        (-1029.49, 4.2, 1.80518),
        (51.911, 14.4, None),
        (179.496, 10.5, 1.64831),
        (-108.731, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4169660A/embodiment-3")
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
