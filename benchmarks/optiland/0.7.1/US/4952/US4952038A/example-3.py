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
    1: (2.531, 16.662, 8.302973),
    2: (10.481, 7.168, 23.30364),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (21.524, 1.7, 1.84666),  # 1
        (15.0, 0.0, None),
        (15.0, 8.113, 1.7725),
        (39.629, d4, None),
        (-32.095, 1.0, 1.834),  # 5
        (13.29, 0.0, None),
        (13.29, 2.025, 1.68893),
        (-87.745, 3.403, None),
        (160.437, 1.617, 1.6935),
        (-19.304, 0.62, None),  # 10
        (-10.585, 1.0, 1.80518),
        (-25.845, 0.236, None),
        (-130.709, 2.092, 1.7495),
        (-13.742, d14, None),
        (-17.099, 1.7, 1.6968),  # 15
        (-74.413, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4952038A/example-3")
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
