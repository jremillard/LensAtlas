"""Telephoto lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d11, d14
    1: (INF, 1.75, 17.51, 11.47, 45.206654),
    2: (902.981187, 0.6, 18.65, 1.26, 55.341893),
}


def rows(d2, d6, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (47.39, 4.74, 1.589),  # 1
        (-1223.349, d2, None),
        (33.356, 5.73, 1.497),
        (542.893, 0.05, None),
        (695.591, 1.99, 1.785),  # 5
        (69.594, d6, None),
        (333.114, 1.25, 1.772),
        (21.85, 3.49, None),
        (-29.268, 2.99, 1.806),
        (-13.321, 1.25, 1.772),  # 10
        (-33.994, d11, None),
        (49.284, 1.25, 1.728),
        (30.565, 2.74, 1.772),
        (-632.129, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726669A/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
