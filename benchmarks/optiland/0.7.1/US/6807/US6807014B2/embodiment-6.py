"""Zoom photo system for a microscope, 45 to 360 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d17, d25
    1: (83.259, 8.032, 0.782, 39.831),
    2: (49.445, 7.404, 15.407, 59.65),
    3: (1.996, 82.045, 20.761, 27.103),
}


def rows(d8, d11, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 121.0, None),  # 1
        (86.4522, 4.36, 1.48749),
        (-104.53, 0.34, None),
        (152.9995, 3.9661, 1.497),
        (-62.2291, 2.9996, 1.834),  # 5
        (-1231.9922, 50.1501, None),
        (78.5162, 4.1, 1.48749),
        (-147.3165, d8, None),
        (162.9484, 2.0, 1.755),
        (17.845, 1.5, 1.7847),  # 10
        (33.4446, d11, None),
        (INF, 1.0, None),
        (16.2349, 4.5112, 1.76182),
        (8.6452, 2.7573, 1.497),
        (-70.5196, 2.6559, None),  # 15
        (29.9158, 1.9672, 1.741),
        (-59.0331, d17, None),
        (INF, 6.0, None),
        (24.2288, 1.2, 1.755),
        (9.0169, 5.3871, None),  # 20
        (-8.1925, 1.4989, 1.8061),
        (19.6718, 3.968, 1.6779),
        (-13.4586, 0.1, None),
        (64.0287, 2.6335, 1.755),
        (-17.5014, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6807014B2/embodiment-6")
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
