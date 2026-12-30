"""Zoom lens, 10 elements, 30.799 to 78.502 mm, f/4.1 to 10.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.8781, 3.792872),
    2: (5.2081, 21.91756),
    3: (1.3241, 48.82024),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.856, 3.0, 1.5186),  # 1
        (56.752, 2.1, None),
        (-21.71, 1.6, 1.78797),
        (131.049, 2.0, None),
        (-57.967, 1.1, 1.77279),  # 5
        (9.708, 4.1, 1.717),
        (-28.234, 0.2, None),
        (23.603, 4.0, 1.54739),
        (-10.646, 1.1, 1.79504),
        (-17.746, 1.86, None),  # 10
        (-99.987, 1.1, 1.61272),
        (-46.043, d12, None),
        (-67.661, 3.3, 1.7495),
        (-16.203, 0.8, None),
        (-17.198, 1.2, 1.86994),  # 15
        (-386.612, 6.1, None),
        (-11.367, 1.2, 1.62041),
        (-27.021, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-18")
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
