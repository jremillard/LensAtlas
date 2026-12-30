"""Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (3718.5, 44.39, 190.9915),
    2: (3717.3, 18.3, 226.0664),
    3: (3716.2, 2.0, 261.8357),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (82.40889, 3.8, 1.743999),  # 1
        (47.3828, 5.77, None),
        (69.10868, 3.8, 1.743999),
        (55.77233, 13.35, None),
        (-215.22899, 3.8, 1.717),  # 5
        (157.62753, 0.3, None),
        (75.68153, 8.0, 1.698944),
        (689.68823, d8, None),
        (167.22555, 6.0, 1.650201),
        (-380.66395, 0.3, None),  # 10
        (80.08665, 5.0, 1.589002),
        (193.65097, 20.03, None),
        (INF, 5.06, None),
        (-65.18179, 3.8, 1.756897),
        (128.38192, 5.63, None),  # 15
        (-156.34279, 7.68, 1.612717),
        (-73.20968, 0.3, None),
        (288.32988, 8.0, 1.589128),
        (-65.44143, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644435A/embodiment-4")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
