"""Zoom projection lens, 6 elements, 80 to 120 mm, f/4.8 to 5.9. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12
    1: (73.4, 163.074874),
    2: (25.97, 208.255572),
}


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-86.323, 3.0, 1.67),  # 1
        (134.482, 55.0, None),
        (-62.394, 6.83, 1.74077),
        (-58.887, d4, None),
        (123.46, 7.01, 1.48749),  # 5
        (-273.751, 0.88, None),
        (47.604, 5.78, 1.64769),
        (134.384, 13.18, None),
        (472.302, 2.5, 1.80518),
        (42.972, 8.0, None),  # 10
        (74.664, 6.6, 1.48749),
        (-190.947, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278698A/embodiment-17")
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
print(json.dumps(out))
