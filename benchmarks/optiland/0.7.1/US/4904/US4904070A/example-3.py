"""Telephoto lens, 8 elements, 100 mm, f/4.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (42.686, 3.63, 1.497),  # 1
    (-53.98, 1.77, None),
    (-49.641, 1.03, 1.7859),
    (350.314, 0.26, None),
    (30.102, 2.7, 1.497),  # 5
    (266.138, 17.15, None),
    (19.911, 0.9, 1.6935),
    (10.032, 3.18, 1.48749),
    (62.429, 5.95, None),
    (36.343, 1.28, 1.76182),  # 10
    (465.854, 0.77, 1.6968),
    (11.548, 17.79, None),
    (-12.821, 1.28, 1.64769),
    (-11.732, 19.213287, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4904070A/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
