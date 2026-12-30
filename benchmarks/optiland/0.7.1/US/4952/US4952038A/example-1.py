"""Zoom lens, 8 elements, 39 to 61 mm, f/4.1 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14, d16
    1: (2.5, 16.182, 8.302849),
    2: (10.428, 6.682, 23.313627),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (22.307, 1.7, 1.80518),  # 1
        (15.0, 0.0, None),
        (15.0, 8.834, 1.7725),
        (40.69, d4, None),
        (-31.543, 1.0, 1.834),  # 5
        (16.189, 0.0, None),
        (16.189, 1.878, 1.68893),
        (-105.981, 3.239, None),
        (190.317, 1.6, 1.6935),
        (-19.108, 0.606, None),  # 10
        (-10.81, 1.0, 1.80518),
        (-25.074, 0.378, None),
        (-179.891, 2.084, 1.7495),
        (-14.573, d14, None),
        (-17.188, 1.7, 1.6968),  # 15
        (-75.68, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4952038A/example-1")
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
