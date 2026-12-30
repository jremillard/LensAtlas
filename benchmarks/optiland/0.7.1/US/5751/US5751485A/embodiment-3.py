"""Telephoto lens, 10 elements, 105 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d11
    1: (INF, 15.15181, 6.15144),
    2: (254.62, 21.84721, 32.39224),
}


def rows(d6, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (74.523, 5.0, 1.77279),  # 1
        (-1424.01, 0.15, None),
        (28.645, 5.0, 1.72),
        (52.701, 2.0, None),
        (87.012, 2.0, 1.7495),  # 5
        (24.5736, d6, None),
        (-32.529, 2.0, 1.68893),
        (344.855, 10.5, 1.7335),
        (-41.801, 3.0, None),
        (178.019, 5.0, 1.6935),  # 10
        (-91.1694, d11, None),
        (-199.138, 4.0, 1.62588),
        (-55.691, 2.0, None),
        (-114.236, 1.8, 1.79668),
        (50.871, 1.8, None),  # 15
        (47.213, 6.0, 1.62588),
        (-234.314, 4.6, None),
        (-38.374, 2.0, 1.80454),
        (-76.9281, 43.746477, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751485A/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
