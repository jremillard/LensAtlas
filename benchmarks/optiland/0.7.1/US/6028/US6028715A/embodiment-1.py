"""Zoom lens, 16 elements, 97 to 41 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15, d33
    1: (59.683, 3.354, 2.975, 8.710447),
    2: (30.111, 31.685, 4.216, 8.710039),
    3: (0.836, 62.203, 2.974, 8.710252),
}


def rows(d5, d11, d15, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (192.507, 4.0, 1.80518),  # 1
        (104.88, 8.8, 1.62041),
        (INF, 0.3, None),
        (144.329, 5.0, 1.62041),
        (519.745, d5, None),  # 5
        (131.972, 2.5, 1.497),
        (30.724, 15.5, None),
        (-107.557, 2.0, 1.497),
        (73.888, 0.3, None),
        (48.844, 4.0, 1.7495),  # 10
        (117.827, d11, None),
        (-64.548, 1.5, 1.497),
        (43.004, 3.0, None),
        (45.905, 3.0, 1.7495),
        (75.913, d15, None),  # 15
        (440.857, 3.0, 1.6968),
        (-84.366, 0.3, None),
        (44.843, 5.2, 1.62041),
        (-60.544, 1.5, 1.70154),
        (93.897, 0.3, None),  # 20
        (INF, 0.0, None),
        (36.102, 1.7, 1.497),
        (29.323, 58.0, None),
        (INF, 10.3, 1.497),
        (-39.366, 1.5, None),  # 25
        (-38.888, 2.8, 1.7495),
        (-90.715, 0.3, None),
        (457.641, 6.0, 1.497),
        (-92.979, 0.3, None),
        (115.076, 5.5, 1.497),  # 30
        (-344.73, 5.0, None),
        (INF, 105.5, 1.5168),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028715A/embodiment-1")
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
