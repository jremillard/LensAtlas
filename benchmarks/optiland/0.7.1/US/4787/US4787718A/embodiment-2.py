"""Zoom lens, 8 elements, 36 to 68 mm, f/2.88 to 5.26. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d16
    1: (5.51, 1.3, 11.41, 7.157839),
    2: (4.67, 2.14, 5.17, 20.625213),
    3: (3.8, 3.01, 1.0, 37.528257),
}


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (21.444, 2.57, 1.62004),  # 1
        (-1320.78, 0.67, None),
        (-30.138, 1.3, 1.7725),
        (23.632, d4, None),
        (32.28, 3.21, 1.58913),  # 5
        (-27.085, 0.1, None),
        (41.929, 3.44, 1.62004),
        (-17.057, 0.19, None),
        (-16.39, 1.3, 1.80518),
        (24.147, d10, None),  # 10
        (32.024, 3.97, 1.64769),
        (-25.334, d12, None),
        (-28.062, 2.45, 1.72342),
        (-21.574, 8.81, None),
        (-15.846, 1.5, 1.6935),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787718A/embodiment-2")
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
